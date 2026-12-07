"""Time-aware salary-gap baseline and next-season backtest.

Input is the standardized player-season output from src/clean.py. No NBA data
or inferred contract labels are supplied. See docs/phase4_models.md.
"""
import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np

TYPES = {'rookie_scale', 'maximum', 'veteran_minimum', 'other', 'unknown'}


def wilson(hits, n):
    """Descriptive 95% interval; independence is an assumption, not guaranteed."""
    if not n:
        return None
    z = 1.959963984540054
    p = hits / n
    denominator = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denominator
    radius = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominator
    return [max(0.0, center - radius), min(1.0, center + radius)]


def prepare(rows, min_minutes):
    prepared, seen = [], set()
    for raw in rows:
        player = raw['player_id'].strip()
        season = raw['season'].strip()
        if not player or len(season) != 4 or not season.isdigit() or (player, season) in seen:
            raise ValueError(f'Invalid or duplicate player-season: {(player, season)}')
        seen.add((player, season))
        item = dict(raw, player_id=player, season=int(season))
        for field in ('minutes', 'performance', 'age', 'salary_share'):
            item[field] = float(raw[field]) if raw[field].strip() else None
            if item[field] is not None and not math.isfinite(item[field]):
                raise ValueError(f'Non-finite {field}')
        if item['minutes'] is not None and item['minutes'] < 0:
            raise ValueError('Negative minutes')
        if item['age'] is not None and item['age'] <= 0:
            raise ValueError('Nonpositive age')
        if item['salary_share'] is not None and item['salary_share'] < 0:
            raise ValueError('Negative salary share')
        item['position'] = raw['position'].strip()
        item['contract_type'] = raw['contract_type'].strip() or 'unknown'
        if item['contract_type'] not in TYPES:
            raise ValueError('Unknown contract type label')
        item['eligible'] = (all(item[x] is not None for x in ('minutes', 'performance', 'age', 'salary_share'))
                            and item['minutes'] >= min_minutes and bool(item['position']))
        prepared.append(item)
    return prepared


def fit_salary(train):
    """Fit OLS on earlier observations only; encode position from training."""
    positions = sorted({r['position'] for r in train})
    if not positions:
        raise ValueError('No eligible training data')
    def design(rows):
        return np.array([[1.0, r['performance'], r['age'], r['minutes'] / 1000.0]
                         + [float(r['position'] == pos) for pos in positions[1:]] for r in rows], dtype=float)
    x = design(train)
    y = np.array([r['salary_share'] for r in train])
    if len(train) <= x.shape[1] or np.linalg.matrix_rank(x) < x.shape[1]:
        raise ValueError('Insufficient or collinear training data for salary model')
    coef = np.linalg.lstsq(x, y, rcond=None)[0]
    return {'positions': positions, 'coef': coef, 'mean': float(y.mean()), 'design': design}


def predict(model, rows):
    if not rows:
        return np.array([])
    if any(r['position'] not in model['positions'] for r in rows):
        raise ValueError('Unseen position in prediction rows')
    return model['design'](rows) @ model['coef']


def backtest(rows, min_minutes=500, top_fraction=0.25):
    """Ranks within contract groups at end of N; checks N+1 out of time."""
    if min_minutes < 0 or not 0 < top_fraction <= 1:
        raise ValueError('Invalid threshold or top fraction')
    rows = prepare(rows, min_minutes)
    seasons = sorted({r['season'] for r in rows})
    index = {(r['player_id'], r['season']): r for r in rows}
    folds = []
    for year in seasons:
        if year + 1 not in seasons:
            continue
        train = [r for r in rows if r['eligible'] and r['season'] < year]
        current = [r for r in rows if r['eligible'] and r['season'] == year]
        if not train or not current:
            continue
        model = fit_salary(train)
        supported = [r for r in current if r['position'] in model['positions']]
        unseen = len(current) - len(supported)
        if not supported:
            continue
        predictions = predict(model, supported)
        current_mae = float(np.mean([abs(p-r['salary_share']) for p, r in zip(predictions, supported)]))
        naive_mae = float(np.mean([abs(model['mean']-r['salary_share']) for r in supported]))
        ranked = []
        for row, pred in zip(supported, predictions):
            ranked.append(dict(row, expected_salary_share=float(pred), gap=float(pred-row['salary_share'])))
        selected = []
        for category in sorted(TYPES):
            group = [r for r in ranked if r['contract_type'] == category and r['gap'] > 0]
            group.sort(key=lambda r: (-r['gap'], r['player_id']))
            group_size = sum(r['contract_type'] == category for r in ranked)
            selected.extend(group[:math.ceil(group_size * top_fraction)])
        selected_ids = {r['player_id'] for r in selected}
        # N+1 expected salary is trained no later than N; no N+1 outcome is used in fitting.
        next_model = fit_salary([r for r in rows if r['eligible'] and r['season'] <= year])
        outcomes = []
        for row in ranked:
            future = index.get((row['player_id'], year + 1))
            if future is None or not future['eligible'] or future['position'] not in next_model['positions']:
                continue
            expected = float(predict(next_model, [future])[0])
            outcomes.append({'player_id': row['player_id'], 'selected': row['player_id'] in selected_ids,
                             'hit': expected - future['salary_share'] > 0,
                             'performance_improved': future['performance'] > row['performance']})
        chosen = [r for r in outcomes if r['selected']]
        selected_hits = sum(r['hit'] for r in chosen)
        all_hits = sum(r['hit'] for r in outcomes)
        folds.append({'season_n': year, 'training_latest_season': max(r['season'] for r in train),
                      'season_n_rows': sum(r['season'] == year for r in rows),
                      'ineligible_season_n_rows': sum(r['season'] == year and not r['eligible'] for r in rows),
                      'candidate_count': len(ranked), 'unseen_position_count': unseen,
                      'selected_count': len(selected), 'selected_with_outcome': len(chosen),
                      'selected_ids': sorted(selected_ids),
                      'candidates_by_contract_type': {category: sum(r['contract_type'] == category for r in ranked) for category in sorted(TYPES)},
                      'selected_by_contract_type': {category: sum(r['contract_type'] == category for r in selected) for category in sorted(TYPES)},
                      'selected_missing_outcome': len(selected)-len(chosen),
                      'all_with_outcome': len(outcomes), 'all_missing_outcome': len(ranked)-len(outcomes),
                      'selected_hits': selected_hits,
                      'selected_hit_rate': selected_hits / len(chosen) if chosen else None,
                      'selected_hit_rate_wilson_95': wilson(selected_hits, len(chosen)),
                      'all_hits': all_hits,
                      'all_hit_rate': all_hits / len(outcomes) if outcomes else None,
                      'all_hit_rate_wilson_95': wilson(all_hits, len(outcomes)),
                      'selected_performance_improved': sum(r['performance_improved'] for r in chosen),
                      'mae_salary_share': current_mae, 'naive_mean_mae_salary_share': naive_mae})
    return {'min_minutes': min_minutes, 'top_fraction': top_fraction, 'folds': folds,
            'definition': 'Hit: positive out-of-time predicted minus observed salary share in N+1.',
            'baseline': 'Hit rate among all eligible season-N candidates with observable N+1 outcomes.',
            'limitations': 'Observed survivors only; salary persistence can mechanically inflate hit rate.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path, help='new output directory')
    parser.add_argument('--sample', action='store_true')
    parser.add_argument('--min-minutes', type=float, default=500)
    args = parser.parse_args()
    sample_dir = Path('data/sample').resolve()
    paths = [args.input.resolve(), args.output.resolve()]
    if args.sample and not all(p.is_relative_to(sample_dir) for p in paths):
        parser.error('--sample requires paths under data/sample/')
    if not args.sample and any(p.is_relative_to(sample_dir) for p in paths):
        parser.error('sample paths require --sample')
    with args.input.open(newline='', encoding='utf-8-sig') as f:
        result = backtest(list(csv.DictReader(f)), args.min_minutes)
    result['data_label'] = 'SYNTHETIC TEST ONLY' if args.sample else 'UNVERIFIED REAL-DATA CANDIDATE'
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / 'backtest.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
