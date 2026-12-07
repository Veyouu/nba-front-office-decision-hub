"""Describe standardized player-season data; no statistical models or findings."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import median

REQUIRED = {'player_id', 'season', 'minutes', 'performance', 'age', 'position',
            'salary_usd', 'cap_usd', 'salary_share', 'contract_type'}
MEASURES = ('minutes', 'performance', 'age', 'salary_share')


def summarize(rows, quality):
    """Return descriptive, season-level counts and numerical ranges."""
    if not rows:
        raise ValueError('Empty player-season data')
    seen, groups = set(), {}
    for row in rows:
        if not REQUIRED.issubset(row):
            raise ValueError(f'Missing required fields: {sorted(REQUIRED - row.keys())}')
        key = (row['player_id'].strip(), row['season'].strip())
        if not key[0] or len(key[1]) != 4 or not key[1].isdigit() or key in seen:
            raise ValueError(f'Invalid or duplicate player-season key: {key}')
        seen.add(key)
        groups.setdefault(key[1], []).append(row)
    if quality.get('output_rows') != len(rows) or quality.get('stats_rows') != len(rows):
        raise ValueError('Quality report row counts do not match input; use the paired report')
    missing_keys = {tuple(k) for k in quality.get('missing_salary_keys', [])}
    observed_missing = {(r['player_id'].strip(), r['season'].strip()) for r in rows if not r['salary_usd'].strip()}
    if missing_keys != observed_missing or quality.get('matched_salary_rows') != len(rows) - len(observed_missing):
        raise ValueError('Quality report missing salary keys do not match input')
    result = []
    for season, group in sorted(groups.items()):
        summaries = {}
        for col in MEASURES:
            values = []
            for row in group:
                if row[col].strip():
                    value = float(row[col])
                    if not math.isfinite(value):
                        raise ValueError(f'{col} contains a non-finite value')
                    values.append(value)
            summaries[col] = {'n': len(values), 'missing': len(group)-len(values),
                              'min': min(values) if values else None,
                              'median': median(values) if values else None,
                              'max': max(values) if values else None}
        types = {}
        for row in group:
            label = row['contract_type'].strip() or 'unknown'
            types[label] = types.get(label, 0) + 1
        result.append({'season': season, 'rows': len(group), 'metrics': summaries,
                       'missing_position': sum(not r['position'].strip() for r in group),
                       'contract_types': types})
    return {'seasons': result, 'rows': len(rows),
            'salary_only_keys': quality.get('salary_only_keys', []),
            'missing_salary_keys': quality['missing_salary_keys']}


def display(value):
    return '—' if value is None else f'{value:.4g}'


def report_text(summary, sample):
    status = 'SYNTHETIC TEST DATA — NOT NBA RESULTS' if sample else 'REAL-DATA CANDIDATE — verify provenance, rights and coverage before use'
    lines = [f'# Exploratory data report: {status}', '',
             'Descriptive counts only. Salary share is a fraction of the salary cap; '
             'a missing salary is not zero. Performance units depend on the documented source metric.', '',
             '| Season end | Player-season rows | Salary share available | Missing salary share | Missing position |',
             '|---|---:|---:|---:|---:|']
    for s in summary['seasons']:
        m = s['metrics']['salary_share']
        lines.append(f"| {s['season']} | {s['rows']} | {m['n']} | {m['missing']} | {s['missing_position']} |")
    lines += ['', '| Season end | Measure | Available | Missing | Minimum | Median | Maximum |',
              '|---|---|---:|---:|---:|---:|---:|']
    for s in summary['seasons']:
        for col, m in s['metrics'].items():
            lines.append(f"| {s['season']} | {col} | {m['n']} | {m['missing']} | {display(m['min'])} | {display(m['median'])} | {display(m['max'])} |")
    lines += ['', '## Contract-type coverage', '', '| Season end | Type | Rows |', '|---|---|---:|']
    for s in summary['seasons']:
        for name, n in sorted(s['contract_types'].items()):
            lines.append(f"| {s['season']} | {name} | {n} |")
    lines += ['', '## Data quality and interpretation', '',
              f"- Player-season rows with missing salary: {len(summary['missing_salary_keys'])}.",
              f"- Salary-only player-season keys: {len(summary['salary_only_keys'])}; inspect the paired quality report for keys.",
              '- These counts do not prove identity matches, salary completeness, source accuracy, or coverage of all NBA players.',
              '- Contract-type frequencies depend on the completeness of the classification; unknown is not a contract category.',
              '- The performance distribution is meaningful only after its metric and units are verified.',
              '- No fatigue or team-payroll analysis is possible without validated game, venue and payroll inputs.',
              '- No salary model, predictive backtest, causal conclusion, or trade recommendation is produced here.', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, type=Path, help='clean.py player_season.csv')
    parser.add_argument('--quality', required=True, type=Path, help='paired clean.py quality_report.json')
    parser.add_argument('--output', required=True, type=Path, help='new output directory')
    parser.add_argument('--sample', action='store_true')
    args = parser.parse_args()
    sample_dir = Path('data/sample').resolve()
    paths = [args.input.resolve(), args.quality.resolve(), args.output.resolve()]
    if args.sample and not all(p.is_relative_to(sample_dir) for p in paths):
        parser.error('--sample requires input, quality report and output under data/sample/')
    if not args.sample and any(p.is_relative_to(sample_dir) for p in paths):
        parser.error('sample paths require --sample and cannot be mixed with real data')
    with args.input.open(newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
    with args.quality.open(encoding='utf-8') as f:
        quality = json.load(f)
    summary = summarize(rows, quality)
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / 'eda_report.md').write_text(report_text(summary, args.sample), encoding='utf-8')
    (args.output / 'eda_summary.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
    print(f'Report created: {args.output / "eda_report.md"}')


if __name__ == '__main__':
    main()
