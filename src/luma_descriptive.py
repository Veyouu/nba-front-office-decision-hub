"""Make a small retrospective report from the licensed LUMA ARC v2 board.

This script does not join salary data or produce predictive findings.
"""
import csv
import hashlib
from collections import Counter
from pathlib import Path

SOURCE = Path('data/raw/luma/arc_v2_season_boards.csv')
OUTPUT = Path('reports/luma_arc_v2_retrospective.md')
EXPECTED_SHA256 = 'e11bc4d54bc50357bcc90e769d1172f9610d35e7b3b9d2a9a76259766927ecf7'
SEASONS = [f'{y}-{(y + 1) % 100:02}' for y in range(2018, 2026)]


def main():
    digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError('Input does not match the documented ARC v2 source checksum')
    with SOURCE.open(newline='', encoding='utf8') as f:
        data = [r for r in csv.DictReader(f) if r['season'] in SEASONS and r['window_years'] == '1']
    keys = [(r['season'], r['pid']) for r in data]
    if len(keys) != len(set(keys)):
        raise ValueError('Duplicate player-season IDs')
    table = []
    for season in SEASONS:
        rows = [r for r in data if r['season'] == season]
        if not rows or any(r['qualified'] not in {'True', 'False'} for r in rows):
            raise ValueError(f'Missing season or invalid qualification: {season}')
        leaders = [r for r in rows if r['qualified'] == 'True' and r['rank'] == '1']
        if len(leaders) != 1:
            raise ValueError(f'Expected one qualified rank-1 player in {season}')
        leader = leaders[0]
        if any(float(r['arc']) > float(leader['arc']) for r in rows if r['qualified'] == 'True'):
            raise ValueError(f'Rank-1 ARC is not the maximum qualified value in {season}')
        table.append((season, len(rows), sum(r['qualified'] == 'True' for r in rows), leader))
    lines = [
        '# Retrospective NBA player impact: LUMA ARC v2',
        '',
        '**Status:** Real source data; descriptive only. Eight completed seasons, 2018–19 through 2025–26.',
        '',
        'This report describes the highest-ranked qualified player on each one-season ARC v2 board in the frozen source. ARC is LUMA’s estimated per-100-possession impact measure, not salary value, wins, VORP, or a direct measure of trade value. The qualification field is the publisher’s; its exact threshold has not been independently verified. Player-season coverage is incomplete relative to an NBA-wide player census.',
        '',
        '| Season | Board rows | Qualified rows | Rank 1 on qualified board | Team in source | Games | ARC v2 |',
        '|---|---:|---:|---|---|---:|---:|',
    ]
    for season, n, qualified, r in table:
        lines.append(f"| {season} | {n} | {qualified} | {r['name']} | {r['team']} | {r['gp']} | {float(r['arc']):.2f} |")
    counts = Counter(r['name'] for _, _, _, r in table)
    frequent, n = counts.most_common(1)[0]
    lines += [
        '',
        f'The source lists {frequent} first in {n} of these eight season boards. This is a count of ranks in one model, not proof of overall superiority or cost effectiveness.',
        '',
        '## Interpretation and limits',
        '',
        '- The boards were generated retrospectively with a later model version; they are not verified information available at each historical decision date. Do not use them as a leakage-free backtest input.',
        '- ARC is an estimate with model error; a rank or decimal difference does not establish a statistically significant difference. It combines production and estimated lineup impact, and separates neither causality nor scouting context.',
        '- Board inclusion, the publisher’s qualification rule, games played, and changes in team context affect comparisons. The team field is the source label, not a reconstruction of every traded-player stint.',
        '- No salary, cap, contract, age, position, trade feasibility, or payroll dataset is joined. This output does not resolve the original contract-value or fatigue questions.',
        '',
        '## Source and reproducibility',
        '',
        'Source: [LUMA Basketball Research](https://lumahoops.org), [NBA repository](https://github.com/lumahoops/NBA), ARC v2 `arc_season_boards.csv`; © 2026 Court Share LLC; [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This report selects one-year rows, counts source rows and displays the qualified rank-1 record for each target season; it modifies the published data by filtering and summarizing it. The license carries no warranties. The source CSV was acquired 2026-12-07, SHA-256 `' + digest + '`.',
        '',
        'Run `python3 src/luma_descriptive.py` from the project root. The script validates the source hash, player-season uniqueness, one rank-1 row per season and ordering; it refuses to overwrite an existing report.',
        '',
    ]
    with OUTPUT.open('x', encoding='utf8') as f:
        f.write('\n'.join(lines))
    print('Created', OUTPUT, 'from', len(data), 'real one-season source rows.')


if __name__ == '__main__':
    main()
