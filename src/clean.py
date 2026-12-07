"""Validate and join *standardized* player-season CSVs; source adapters are pending.

These inputs are an explicit project contract, not the schema of any publisher.
Use --sample only with files under data/sample and never for real findings.
"""
import argparse
import csv
import json
from pathlib import Path

STATS_FIELDS = {'player_id', 'season', 'player_name', 'team_id', 'minutes', 'performance', 'age', 'position'}
SALARY_FIELDS = {'player_id', 'season', 'salary_usd', 'cap_usd', 'contract_type'}
TYPES = {'rookie_scale', 'maximum', 'veteran_minimum', 'other', 'unknown'}


def read_rows(path, required):
    with path.open(newline='', encoding='utf-8-sig') as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f'{path}: missing or duplicated headers')
        missing = required - set(reader.fieldnames)
        if missing:
            raise ValueError(f'{path}: missing columns: {sorted(missing)}')
        rows = list(reader)
    if not rows:
        raise ValueError(f'{path}: empty input')
    return rows


def key(row):
    result = (row['player_id'].strip(), row['season'].strip())
    if not all(result):
        raise ValueError('player_id and season are required')
    if len(result[1]) != 4 or not result[1].isdigit():
        raise ValueError('season must be the four-digit season-end year')
    return result


def unique_index(rows, label):
    index = {}
    for row in rows:
        k = key(row)
        if k in index:
            raise ValueError(f'{label}: duplicate player-season {k}; resolve trades upstream')
        index[k] = row
    return index


def number(value, label, minimum=None, strictly_positive=False):
    import math
    try:
        n = float(value)
    except (ValueError, TypeError):
        raise ValueError(f'{label}: expected a number, got {value!r}') from None
    if not math.isfinite(n) or (minimum is not None and n < minimum) or (strictly_positive and n <= 0):
        raise ValueError(f'{label}: out of range: {value!r}')
    return n


def clean(stats, salaries):
    """Left join one validated salary record per player-season onto season totals."""
    stat_index = unique_index(stats, 'stats')
    salary_index = unique_index(salaries, 'salary')
    output, missing_salary = [], []
    for (player_id, season), row in stat_index.items():
        minutes = number(row['minutes'], 'minutes', minimum=0)
        age = number(row['age'], 'age', strictly_positive=True)
        performance = number(row['performance'], 'performance')
        if not row['player_name'].strip():
            raise ValueError('player_name is required')
        salary = salary_index.get((player_id, season))
        result = {'player_id': player_id, 'season': season, 'player_name': row['player_name'].strip(),
                  'team_id': row['team_id'].strip(), 'minutes': minutes, 'performance': performance,
                  'age': age, 'position': row['position'].strip(), 'salary_usd': '', 'cap_usd': '',
                  'salary_share': '', 'contract_type': 'unknown'}
        if salary is None or not salary['salary_usd'].strip():
            missing_salary.append([player_id, season])
        else:
            salary_usd = number(salary['salary_usd'], 'salary_usd', minimum=0)
            cap_usd = number(salary['cap_usd'], 'cap_usd', strictly_positive=True)
            contract_type = salary['contract_type'].strip() or 'unknown'
            if contract_type not in TYPES:
                raise ValueError(f'invalid contract_type: {contract_type}')
            result.update(salary_usd=salary_usd, cap_usd=cap_usd,
                          salary_share=salary_usd / cap_usd, contract_type=contract_type)
        output.append(result)
    report = {'stats_rows': len(stats), 'salary_rows': len(salaries), 'output_rows': len(output),
              'matched_salary_rows': len(output) - len(missing_salary),
              'missing_salary_keys': missing_salary,
              'salary_only_keys': [list(k) for k in sorted(salary_index.keys() - stat_index.keys())],
              'note': 'Player IDs must be reconciled before this join; unmatched IDs are not automatically name-matched.'}
    return output, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stats', required=True, type=Path)
    parser.add_argument('--salaries', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path, help='New output directory; must not exist')
    parser.add_argument('--sample', action='store_true', help='Permit only labeled synthetic data/sample inputs and outputs')
    args = parser.parse_args()
    sample = Path('data/sample').resolve()
    paths = [args.stats.resolve(), args.salaries.resolve()]
    out = args.output.resolve()
    if args.sample:
        if not all(p.is_relative_to(sample) for p in paths) or not out.is_relative_to(sample):
            parser.error('--sample requires inputs and output under data/sample/')
    elif any(p.is_relative_to(sample) for p in paths) or out.is_relative_to(sample):
        parser.error('sample paths require --sample and cannot be mixed with real data')
    rows, report = clean(read_rows(args.stats, STATS_FIELDS), read_rows(args.salaries, SALARY_FIELDS))
    args.output.mkdir(parents=True, exist_ok=False)
    with (args.output / 'player_season.csv').open('x', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    with (args.output / 'quality_report.json').open('x', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
        f.write('\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
