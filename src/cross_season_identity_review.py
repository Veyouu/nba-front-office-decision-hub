"""Identify exact-name leads outside the same-season player universe.

These candidates must not be used as certified identities without review.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path
from identity_review import norm

QUEUE = Path('data/processed/identity/salary_identity_review.csv')
ALIASES = Path('data/processed/identity/researched_aliases.csv')
NAMES = Path('data/raw/luma/hib_players.csv')
ARC = Path('data/raw/luma/arc_v2_season_boards.csv')
OUT = Path('data/processed/identity/cross_season_name_review.csv')


def main():
    index = defaultdict(dict)
    with NAMES.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            index[norm(r['name'])][r['nba_id']] = r['name']
    with ARC.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            index[norm(r['name'])][r['pid']] = r['name']
    with ALIASES.open(newline='', encoding='utf8') as f:
        researched = {(r['season'], r['salary_name']) for r in csv.DictReader(f)}
    output = []
    with QUEUE.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            if r['status'] != 'unresolved' or (r['season'], r['salary_name']) in researched:
                continue
            candidates = index[norm(r['salary_name'])]
            pid, name = next(iter(candidates.items())) if len(candidates) == 1 else ('', '')
            output.append({'season': r['season'], 'salary_name': r['salary_name'],
                           'salary_team': r['salary_team'], 'candidate_id': pid,
                           'candidate_name': name, 'candidate_count': len(candidates),
                           'status': 'cross_season_exact_needs_review' if pid else 'unresolved'})
    with OUT.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=output[0].keys())
        writer.writeheader()
        writer.writerows(output)
    print('Rows:', len(output), 'statuses:', dict(Counter(r['status'] for r in output)))
    print('No identity or salary row was approved.')


if __name__ == '__main__':
    main()
