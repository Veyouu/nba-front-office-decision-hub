"""Load validated real ARC CSVs into the empty ARC MySQL tables.

The MySQL schema must already exist. Credentials are handled by the mysql
client's normal configuration, not stored in this script. No table is cleared.
"""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import subprocess


def sql_text(value):
    # UTF-8 hex literals avoid dependence on MySQL quote/backslash modes.
    return "CONVERT(X'" + value.encode('utf-8').hex() + "' USING utf8mb4)"


def number(value):
    try:
        parsed = Decimal(value)
        if not parsed.is_finite():
            raise ValueError('Non-finite number')
        return str(parsed)
    except InvalidOperation as exc:
        raise ValueError(f'Invalid numeric value: {value}') from exc


def rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def values(row, columns, numeric):
    return '(' + ','.join(number(row[c]) if c in numeric else sql_text(row[c]) for c in columns) + ')'


def generate_sql(folder):
    tables = [
        ('arc_player', ('player_id', 'player_name'), set()),
        ('arc_season', ('season', 'season_start_year'), {'season_start_year'}),
        ('arc_player_season', ('season', 'player_id', 'source_team', 'games', 'arc_per_100',
         'impact_per_100', 'offense_per_100', 'defense_per_100', 'qualified', 'source_rank',
         'model_version'), {'games', 'arc_per_100', 'impact_per_100', 'offense_per_100',
         'defense_per_100', 'qualified', 'source_rank'}),
    ]
    statements = ['SET NAMES utf8mb4;', 'START TRANSACTION;']
    for table, columns, numeric in tables:
        data = rows(folder / (table + '.csv'))
        for row in data:
            if table == 'arc_player_season':
                if row['qualified'] not in ('true', 'false'):
                    raise ValueError('Invalid qualification flag')
                row['qualified'] = '1' if row['qualified'] == 'true' else '0'
        for start in range(0, len(data), 250):
            batch = data[start:start + 250]
            statements.append('INSERT INTO ' + table + ' (' + ','.join(columns) + ') VALUES\n' +
                              ',\n'.join(values(row, columns, numeric) for row in batch) + ';')
    statements.append('COMMIT;')
    return '\n'.join(statements) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mysql', default='mysql', help='Path to MySQL client')
    parser.add_argument('--socket', required=True, help='Local MySQL socket')
    parser.add_argument('--database', required=True, help='Existing database with empty ARC tables')
    parser.add_argument('--folder', type=Path, default=Path('data/powerbi'))
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_]+', args.database):
        raise ValueError('Database name must contain only letters, numbers and underscores')
    from validate_arc_tables import validate
    validate(Path('data/raw/luma/arc_v2_season_boards.csv'), args.folder)
    subprocess.run([args.mysql, '--protocol=socket', '--socket=' + args.socket, args.database],
                   input=generate_sql(args.folder), text=True, check=True)
    print('Loaded reconciled ARC tables; source and SQL inputs were not modified.')


if __name__ == '__main__':
    main()
