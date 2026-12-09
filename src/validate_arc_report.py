"""Check published ARC report table and its rank-count headline against raw data."""
import csv
from collections import Counter
from pathlib import Path
from validate_arc_tables import EXPECTED_HASH, EXPECTED_SEASONS
import hashlib

SOURCE = Path('data/raw/luma/arc_v2_season_boards.csv')
REPORT = Path('reports/luma_arc_v2_retrospective.md')


def main():
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != EXPECTED_HASH:
        raise ValueError('Unexpected source checksum')
    with SOURCE.open(encoding='utf-8', newline='') as f:
        source = [r for r in csv.DictReader(f) if r['window_years'] == '1'
                  and r['season'] in EXPECTED_SEASONS]
    totals = Counter(r['season'] for r in source)
    qualified = Counter(r['season'] for r in source if r['qualified'] == 'True')
    top = [r for r in source if r['qualified'] == 'True' and r['rank'] == '1']
    if len(top) != 8 or {r['season'] for r in top} != EXPECTED_SEASONS:
        raise ValueError('Expected one qualified first-ranked record per season')
    lines = REPORT.read_text(encoding='utf-8').splitlines()
    report_rows = {}
    for line in lines:
        if line.startswith('| 20'):
            cells = [c.strip() for c in line.strip('|').split('|')]
            if cells[0] in report_rows:
                raise ValueError('Duplicate report season')
            report_rows[cells[0]] = cells
    expected = {r['season']: [r['season'], str(totals[r['season']]),
                 str(qualified[r['season']]), r['name'], r['team'], r['gp'],
                 f'{float(r["arc"]):.2f}'] for r in top}
    if report_rows != expected:
        raise ValueError('Report table differs from raw source')
    counts = Counter(r['name'] for r in top)
    if counts['Nikola Jokić'] != 3 or 'Nikola Jokić first in 3 of these eight season boards' not in '\n'.join(lines):
        raise ValueError('Rank-count statement does not reconcile')
    print('PASS: all eight report table rows and Jokić rank count match the frozen source')


if __name__ == '__main__':
    main()
