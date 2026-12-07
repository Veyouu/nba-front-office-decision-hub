"""Read-only structural audit of the local salary workbook and schedule extract.

Run from the repository root. Outputs counts only; it does not join, clean,
write, or authorize use of source data. Requires openpyxl.
"""
import collections
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata

import openpyxl

WORKBOOK = Path('data/raw/salary/Annual salaries of athletes from 10 professional sports (2014_2023).xlsx')
PLAYERS = Path('data/raw/luma/hib_players.csv')
SCHEDULE = Path('data/raw/hoopr/nba_games_partial_lines_80001_82000.csv')
NBA_TEAMS = {'ATL','BOS','BKN','CHA','CHI','CLE','DAL','DEN','DET','GS',
             'HOU','IND','LAC','LAL','MEM','MIA','MIL','MIN','NO','NY',
             'OKC','ORL','PHI','PHX','POR','SAC','SA','TOR','UTAH','WSH'}


def normalized(name):
    decomposed = unicodedata.normalize('NFKD', str(name).casefold())
    no_accents = ''.join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r'[^a-z0-9]', '', no_accents)


def main():
    if not all(p.is_file() for p in (WORKBOOK, PLAYERS, SCHEDULE)):
        raise SystemExit('One or more documented audit inputs are missing.')
    book = openpyxl.load_workbook(WORKBOOK, read_only=True, data_only=True)
    with PLAYERS.open(newline='', encoding='utf-8') as file:
        players = list(csv.DictReader(file))
    audits = []
    for y in range(18, 24):
        sheet = book[f'NBA{y}']
        rows = [r for r in sheet.iter_rows(min_row=2, values_only=True)
                if isinstance(r[3], (int, float)) and not isinstance(r[3], bool)]
        names = collections.Counter(normalized(r[1]) for r in rows if r[1])
        season = f'20{y}-{y+1:02d}'
        player_names = collections.Counter(normalized(p['name']) for p in players if p['season'] == season)
        match = sum(names[k] for k in names if names[k] == 1 and player_names[k] == 1)
        audits.append({'sheet': sheet.title, 'proposed_season': season, 'salary_rows': len(rows),
                       'missing_player_name': sum(not r[1] for r in rows),
                       'missing_team_position_text': sum(not r[2] for r in rows),
                       'duplicate_normalized_names': sum(n for n in names.values() if n > 1),
                       'player_file_rows': sum(player_names.values()) if player_names else None,
                       'unambiguous_normalized_name_pairs': match if player_names else None,
                       'salary_rows_without_unique_name_pair': len(rows)-match if player_names else None})
    with SCHEDULE.open(newline='', encoding='utf-8') as file:
        rows = list(csv.DictReader(file))
    regular = [r for r in rows if r['season'] == '2019' and r['season_type'] == '2']
    nba = [r for r in regular if r['home_abbreviation'] in NBA_TEAMS and r['away_abbreviation'] in NBA_TEAMS]
    team_counts = collections.Counter(team for r in nba for team in (r['home_abbreviation'], r['away_abbreviation']))
    report = {'workbook_sha256': hashlib.sha256(WORKBOOK.read_bytes()).hexdigest(),
              'workbook_sheets': [s for s in book.sheetnames if re.fullmatch(r'NBA\d{2}', s)],
              'salary_audit': audits,
              'schedule_extract_sha256': hashlib.sha256(SCHEDULE.read_bytes()).hexdigest(),
              'schedule_2019_regular_labeled_rows': len(regular),
              'schedule_2019_excluded_non_nba_team_rows': len(regular)-len(nba),
              'schedule_2019_nba_team_game_rows': len(nba),
              'schedule_2019_distinct_game_ids': len({r['id'] for r in nba}),
              'schedule_2019_teams': len(team_counts),
              'schedule_2019_teams_with_82_games': sum(n == 82 for n in team_counts.values()),
              'schedule_2019_missing_venue': sum(not r['venue_full_name'] for r in nba),
              'caveat': 'Name matching is diagnostic only; it does not establish player identity, completeness, or permission.'}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
