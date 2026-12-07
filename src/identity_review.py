"""Make a review queue; proposed names and IDs are never automatic verified identities."""
import csv
import difflib
import unicodedata
import re
from collections import Counter, defaultdict
from pathlib import Path
import openpyxl

SALARY = Path('data/raw/salary/Annual salaries of athletes from 10 professional sports (2014_2023).xlsx')
NAMES = Path('data/raw/luma/hib_players.csv')
MINUTES = Path('data/raw/luma/hib_minutes.csv')
ARC = Path('data/raw/luma/arc_v2_season_boards.csv')
OUT = Path('data/processed/identity/salary_identity_review.csv')


def norm(name):
    raw = unicodedata.normalize('NFKD', str(name).casefold())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in raw if not unicodedata.combining(c)))


def main():
    book = openpyxl.load_workbook(SALARY, read_only=True, data_only=True)
    by_season = defaultdict(list)
    with NAMES.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            by_season[r['season']].append({'id': r['nba_id'], 'name': r['name']})
    with ARC.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            if r['season'] == '2018-19' and r['window_years'] == '1':
                by_season[r['season']].append({'id': r['pid'], 'name': r['name']})
    stints = defaultdict(set)
    with MINUTES.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            stints[(r['season'], r['nba_id'])].add(r['team'])
    output = []
    for y in range(18, 24):
        season = f'20{y}-{y+1:02d}'
        roster = by_season[season]
        index = defaultdict(list)
        for p in roster:
            index[norm(p['name'])].append(p)
        rows = [r for r in book[f'NBA{y}'].iter_rows(min_row=2, values_only=True)
                if isinstance(r[3], (int, float)) and not isinstance(r[3], bool) and r[1]]
        source_count = Counter(norm(r[1]) for r in rows)
        for r in rows:
            name = str(r[1]).strip()
            team = str(r[2]).split(',')[0].strip()
            matches = index[norm(name)]
            if len(matches) == 1 and source_count[norm(name)] == 1:
                candidate = matches[0]
                teams = stints[(season, candidate['id'])]
                evidence = 'team_in_game_minutes' if team in teams else ('team_not_in_game_minutes' if teams else 'team_unavailable')
                status = 'candidate_needs_review'
                suggestions = ''
            else:
                candidate = {'id': '', 'name': ''}
                evidence = 'not_checked'
                status = 'unresolved'
                # Suggestions are leads only; they are never used as a join.
                candidates = difflib.get_close_matches(norm(name), list(index), n=3, cutoff=0.8)
                suggestions = ' | '.join(p['name'] + ' [' + p['id'] + ']' for key in candidates for p in index[key])
            output.append({'season': season, 'salary_name': name, 'salary_team': team,
                           'candidate_nba_id': candidate['id'], 'candidate_name': candidate['name'],
                           'team_evidence': evidence, 'name_suggestions': suggestions,
                           'status': status, 'reviewer_note': ''})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=output[0].keys())
        writer.writeheader()
        writer.writerows(output)
    print('Created review queue:', OUT)
    print('Rows by season and status:')
    for (season, status, evidence), count in sorted(Counter((r['season'],r['status'],r['team_evidence']) for r in output).items()):
        print(season, status, evidence, count)
    print('No identity was approved or joined automatically.')


if __name__ == '__main__':
    main()
