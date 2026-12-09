"""Cross-check researched identity leads against local review and ARC files.

Evidence supports candidate people only. It does not certify workbook salary,
team attribution, a production join or permission to publish salary figures.
"""
import argparse
import csv
from collections import Counter
from pathlib import Path

EVIDENCE = Path('docs/identity_evidence_candidates_2026-12-09.csv')
QUEUE = Path('data/processed/identity/cross_season_name_review.csv')
PREVIOUS = Path('data/processed/identity/researched_aliases_additional.csv')
ARC = Path('data/powerbi/arc_player_season.csv')
OUT = Path('data/processed/identity/researched_remaining_2026-12-09.csv')


def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=OUT)
    args = parser.parse_args()
    leads = read(EVIDENCE)
    by_name = {r['salary_name']: r for r in leads}
    if len(by_name) != len(leads):
        raise ValueError('Duplicate researched name')
    previous = {(r['season'], r['salary_name']) for r in read(PREVIOUS)}
    queue = [r for r in read(QUEUE) if r['status'] == 'unresolved' and (r['season'], r['salary_name']) not in previous]
    arc_keys = {(r['season'], r['player_id']) for r in read(ARC)}
    output = []
    for row in queue:
        lead = by_name.get(row['salary_name'])
        if not lead:
            continue
        pid = lead['suggested_nba_id']
        present = 'yes' if pid and (row['season'], pid) in arc_keys else ('no' if pid else 'unknown_id')
        output.append({'season': row['season'], 'salary_name': row['salary_name'],
                       'salary_team': row['salary_team'], 'suggested_nba_id': pid,
                       'candidate_name': lead['candidate_name'], 'arc_same_season': present,
                       'identity_source': lead['identity_source'], 'supporting_source': lead['supporting_source'],
                       'status': 'candidate_only_not_approved_or_salary_certified'})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x', encoding='utf-8', newline='') as f:
        fields = ['season','salary_name','salary_team','suggested_nba_id','candidate_name','arc_same_season','identity_source','supporting_source','status']
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)
    print('Previously unmatched rows:', len(queue), '; researched leads:', len(output),
          '; ARC presence:', dict(Counter(r['arc_same_season'] for r in output)))
    print('Candidate leads do not establish salary validity, rights, or team allocation.')


if __name__ == '__main__':
    main()
