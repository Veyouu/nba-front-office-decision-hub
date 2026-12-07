"""Add evidence-backed identity leads without modifying the original queue."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

QUEUE = Path('data/processed/identity/salary_identity_review.csv')
MINUTES = Path('data/raw/luma/hib_minutes.csv')
OUT = Path('data/processed/identity/researched_aliases.csv')

# Each named alias was checked against a primary biography or league/team source.
# These identify a person; they do not independently authenticate salary or contract.
ALIASES = {
    'Jimmy Butler': ('202710', 'Jimmy Butler III', 'https://www.nba.com/player/202710/jimmy-butler/bio'),
    'Mohamed Bamba': ('1628964', 'Mo Bamba', 'https://www.nba.com/player/1628964/bio'),
    'Ishmael Smith': ('202397', 'Ish Smith', 'https://www.nba.com/rockets/news/ish_smith_making_the_most__h_2010_11_08.html'),
    'Louis Williams': ('101150', 'Lou Williams', 'https://www.nba.com/lakers/news/160425_williamscapsule'),
    'Nicolas Claxton': ('1629651', 'Nic Claxton', 'https://gleague.nba.com/player/1629651/nicolas-claxton'),
    "Nah'Shon Hyland": ('1630538', 'Bones Hyland', 'https://www.nba.com/nuggets/news/nuggets-no-26-2021'),
    'Kenyon Martin Jr.': ('1630231', 'KJ Martin', 'https://gleague.nba.com/player/1630231/kj-martin'),
    'Sviatoslav Mykhailiuk': ('1629004', 'Svi Mykhailiuk', 'https://kuathletics.com/news/2026/4/7/mens-basketball-jayhawks-in-the-nba-update'),
}


def main():
    teams = defaultdict(set)
    with MINUTES.open(newline='', encoding='utf8') as f:
        for row in csv.DictReader(f):
            teams[(row['season'], row['nba_id'])].add(row['team'])
    rows = []
    with QUEUE.open(newline='', encoding='utf8') as f:
        for row in csv.DictReader(f):
            if row['status'] != 'unresolved' or row['salary_name'] not in ALIASES:
                continue
            pid, name, url = ALIASES[row['salary_name']]
            player_teams = teams[(row['season'], pid)]
            team_check = ('team_in_game_minutes' if row['salary_team'] in player_teams else
                          'team_not_in_game_minutes' if player_teams else 'team_unavailable')
            rows.append({'season': row['season'], 'salary_name': row['salary_name'],
                         'salary_team': row['salary_team'], 'nba_id': pid, 'nba_name': name,
                         'identity_evidence': url, 'team_evidence': team_check,
                         'status': 'alias_documented_salary_row_not_certified'})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print('Evidence-backed alias rows:', len(rows))
    print('Team evidence:', dict(Counter(r['team_evidence'] for r in rows)))
    print('Created', OUT)


if __name__ == '__main__':
    main()
