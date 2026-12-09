"""Compare every MySQL ARC row to the independently reconciled CSV tables."""
import argparse
import csv
from decimal import Decimal
from pathlib import Path
import re
import subprocess

TABLES = {
    'arc_player': ('player_id', 'player_name'),
    'arc_season': ('season', 'season_start_year'),
    'arc_player_season': ('season', 'player_id', 'source_team', 'games', 'arc_per_100',
                          'impact_per_100', 'offense_per_100', 'defense_per_100',
                          'qualified', 'source_rank', 'model_version'),
}
NUMBERS = {'season_start_year', 'games', 'arc_per_100', 'impact_per_100',
           'offense_per_100', 'defense_per_100', 'qualified', 'source_rank'}


def normalized(row, columns):
    result = []
    for column, value in zip(columns, row):
        if column == 'qualified':
            value = {'true': '1', 'false': '0'}.get(value, value)
        result.append(Decimal(value) if column in NUMBERS else value)
    return tuple(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mysql', default='mysql')
    parser.add_argument('--socket', required=True)
    parser.add_argument('--database', required=True)
    parser.add_argument('--folder', type=Path, default=Path('data/powerbi'))
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_]+', args.database):
        raise ValueError('Invalid database name')
    from validate_arc_tables import validate
    validate(Path('data/raw/luma/arc_v2_season_boards.csv'), args.folder)
    for table, columns in TABLES.items():
        with (args.folder / (table + '.csv')).open(encoding='utf-8', newline='') as f:
            source = list(csv.DictReader(f))
        expected = sorted(normalized([r[c] for c in columns], columns) for r in source)
        query = 'SELECT ' + ','.join(columns) + ' FROM ' + table
        proc = subprocess.run([args.mysql, '--protocol=socket', '--socket=' + args.socket,
                               '--batch', '--raw', '--skip-column-names', '--default-character-set=utf8mb4',
                               args.database, '-e', query], text=True, capture_output=True, check=True)
        actual = sorted(normalized(line.split('\t'), columns) for line in proc.stdout.splitlines())
        if expected != actual:
            raise ValueError(f'{table}: MySQL rows differ from the validated CSV')
        print(f'{table}: {len(actual)} rows match')


if __name__ == '__main__':
    main()
