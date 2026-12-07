"""Extract comparable fields from the eight unmodified schedule Parquet files.

The output is a local source-review extract, not a cleared analytical dataset.
"""
import csv
from collections import Counter
from pathlib import Path
import pyarrow.parquet as pq

ROOT = Path('data/raw/hoopr/schedules')
OUT = Path('data/processed/venue/parquet_schedule_selected.csv')
COLUMNS = ['game_id', 'season', 'season_type', 'game_date', 'date',
           'home_abbreviation', 'away_abbreviation', 'home_score', 'away_score',
           'neutral_site', 'venue_id', 'venue_full_name', 'venue_address_city',
           'venue_address_state', 'status_type_completed']
TEAMS = set('ATL BOS BKN CHA CHI CLE DAL DEN DET GS HOU IND LAC LAL MEM MIA MIL MIN NO NY OKC ORL PHI PHX POR SAC SA TOR UTAH WSH'.split())


def main():
    counts = Counter()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        for year in range(2019, 2027):
            table = pq.read_table(ROOT / f'nba_schedule_{year}.parquet', columns=COLUMNS)
            rows = table.to_pylist()
            counts[(year, 'all_rows')] = len(rows)
            seen = set()
            for row in rows:
                if row['season'] != year or row['season_type'] != 2 or not row['status_type_completed']:
                    continue
                if row['home_abbreviation'] not in TEAMS or row['away_abbreviation'] not in TEAMS:
                    continue
                writer.writerow(row)
                counts[(year, 'regular_nba_completed')] += 1
                if row['game_id'] in seen:
                    counts[(year, 'duplicate_ids')] += 1
                seen.add(row['game_id'])
                if not row['venue_full_name']:
                    counts[(year, 'missing_venue_name')] += 1
                if not row['venue_id']:
                    counts[(year, 'missing_venue_id')] += 1
    for year in range(2019, 2027):
        print(year, *(f'{label}={counts[(year, label)]}' for label in
                     ['all_rows', 'regular_nba_completed', 'duplicate_ids', 'missing_venue_name', 'missing_venue_id']))
    print('Created', OUT)


if __name__ == '__main__':
    main()
