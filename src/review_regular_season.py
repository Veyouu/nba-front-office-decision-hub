"""Remove known NBA Cup finals from the local schedule review extract.

This is a review artifact, not a cleared or venue-validated game dataset.
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

CUP_FINALS = {'401607495': '2024', '401734908': '2025', '401809839': '2026'}


def filter_schedule(rows):
    seen = set()
    finals_found = set()
    kept = []
    for row in rows:
        game_id, season = row['game_id'], row['season']
        if not game_id or game_id in seen:
            raise ValueError(f'Missing or duplicate schedule game ID: {game_id!r}')
        seen.add(game_id)
        if game_id in CUP_FINALS:
            if season != CUP_FINALS[game_id]:
                raise ValueError(f'Unexpected season for Cup final {game_id}')
            finals_found.add(game_id)
            continue
        kept.append(row)
    if finals_found != set(CUP_FINALS):
        raise ValueError('Schedule does not contain each documented Cup final exactly once')
    return kept, finals_found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=Path('data/processed/venue/parquet_schedule_selected.csv'))
    parser.add_argument('--output', type=Path, default=Path('data/processed/venue/regular_season_review.csv'))
    parser.add_argument('--summary', type=Path, default=Path('data/processed/venue/regular_season_review_summary.json'))
    args = parser.parse_args()
    with args.input.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        fields, input_rows = reader.fieldnames, list(reader)
    kept, finals = filter_schedule(input_rows)
    if args.output.exists() or args.summary.exists():
        raise FileExistsError('Review output or summary already exists; choose new paths')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(kept)
    summary = {'input_rows': len(input_rows), 'excluded_cup_final_ids': sorted(finals),
               'retained_rows': len(kept), 'rows_by_season_end_year': dict(sorted(Counter(r['season'] for r in kept).items())),
               'status': 'Review only; source rights, game coverage, venue and neutral status unresolved.'}
    with args.summary.open('x', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)
        f.write('\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
