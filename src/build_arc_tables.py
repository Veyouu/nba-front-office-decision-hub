"""Build a small, descriptive ARC-only Power BI dataset from the frozen source.

This is not a salary/value model. Output files are created exclusively; existing
files must be preserved, so use a new directory for subsequent runs.
"""
import argparse
import csv
import hashlib
from pathlib import Path

SOURCE_HASH = 'e11bc4d54bc50357bcc90e769d1172f9610d35e7b3b9d2a9a76259766927ecf7'
SEASONS = tuple(f'{year}-{(year + 1) % 100:02}' for year in range(2018, 2026))
FACT_FIELDS = ('season', 'player_id', 'source_team', 'games', 'arc_per_100',
               'impact_per_100', 'offense_per_100', 'defense_per_100',
               'qualified', 'source_rank', 'model_version')


def create_tables(source):
    if hashlib.sha256(source.read_bytes()).hexdigest() != SOURCE_HASH:
        raise ValueError('Source checksum does not match the documented ARC snapshot')
    with source.open(newline='', encoding='utf-8') as handle:
        rows = [r for r in csv.DictReader(handle)
                if r['window_years'] == '1' and r['season'] in SEASONS]
    if {row['season'] for row in rows} != set(SEASONS):
        raise ValueError('Missing a target season')
    players = {}
    seen = set()
    facts = []
    for row in rows:
        key = row['season'], row['pid']
        if key in seen or not all(key):
            raise ValueError(f'Duplicate or missing player-season key: {key}')
        seen.add(key)
        if row['pid'] in players and players[row['pid']] != row['name']:
            raise ValueError(f'Conflicting names for player {row["pid"]}')
        players[row['pid']] = row['name']
        if row['qualified'] not in ('True', 'False'):
            raise ValueError('Invalid source qualification flag')
        facts.append(dict(season=row['season'], player_id=row['pid'],
            source_team=row['team'], games=row['gp'], arc_per_100=row['arc'],
            impact_per_100=row['impact'], offense_per_100=row['O'],
            defense_per_100=row['D'], qualified=row['qualified'].lower(),
            source_rank=row['rank'], model_version='ARC v2'))
    return {
        'arc_player_season.csv': (FACT_FIELDS, facts),
        'arc_player.csv': (('player_id', 'player_name'),
                           [{'player_id': k, 'player_name': v} for k, v in sorted(players.items())]),
        'arc_season.csv': (('season', 'season_start_year'),
                           [{'season': s, 'season_start_year': s[:4]} for s in SEASONS]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=Path('data/raw/luma/arc_v2_season_boards.csv'))
    parser.add_argument('--output', type=Path, default=Path('data/powerbi'))
    args = parser.parse_args()
    tables = create_tables(args.source)
    args.output.mkdir(parents=True, exist_ok=True)
    existing = [str(args.output / name) for name in tables if (args.output / name).exists()]
    if existing:
        raise FileExistsError('Will not overwrite existing output: ' + ', '.join(existing))
    for name, (fields, rows) in tables.items():
        with (args.output / name).open('x', encoding='utf-8', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
        print(f'{name}: {len(rows)} rows')


if __name__ == '__main__':
    main()
