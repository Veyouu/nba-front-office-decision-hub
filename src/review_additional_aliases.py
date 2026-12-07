"""Record a second set of independently researched player aliases."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

INPUT = Path('data/processed/identity/cross_season_name_review.csv')
OUT = Path('data/processed/identity/researched_aliases_additional.csv')
MINUTES = Path('data/raw/luma/hib_minutes.csv')
EVIDENCE = {
    'Kevin Knox': ('1628995', 'Kevin Knox II', 'https://www.nba.com/blazers/news/trail-blazers-acquire-kevin-knox-ii-and-five-future-second-round-picks-in-three-team-trade'),
    'Reggie Bullock': ('203493', 'Reggie Bullock Jr.', 'https://www.nba.com/player/203493/reggie-bullock/profile'),
    'Harry Giles': ('1628385', 'Harry Giles III', 'https://gleague.nba.com/player/1628385/harry-giles-iii'),
    'Bruce Brown Jr.': ('1628971', 'Bruce Brown', 'https://www.nba.com/pelicans/news/five-things-to-know-about-pelicans-guard-forward-bruce-brown'),
    'Herb Jones': ('1630529', 'Herbert Jones', 'https://www.nba.com/player/1630529/herbert-jones'),
    'Brandon Boston Jr': ('1630527', 'Brandon Boston', 'https://gleague.nba.com/player/1630527'),
    'Wesley Iwundu': ('1628411', 'Wes Iwundu', 'https://www.nba.com/news/wesley-iwundu'),
    'Ishmail Wainright': ('1630688', 'Ish Wainright', 'https://www.nba.com/suns/features/journey-joy'),
    'Jeff Dowtin': ('1630288', 'Jeff Dowtin Jr.', 'https://www.nba.com/player/1630288/jeff-dowtin'),
}


def main():
    teams = defaultdict(set)
    with MINUTES.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            teams[(r['season'], r['nba_id'])].add(r['team'])
    output = []
    with INPUT.open(newline='', encoding='utf8') as f:
        for r in csv.DictReader(f):
            if r['status'] != 'unresolved' or r['salary_name'] not in EVIDENCE:
                continue
            pid, name, url = EVIDENCE[r['salary_name']]
            stints = teams[(r['season'], pid)]
            team_check = 'team_in_game_minutes' if r['salary_team'] in stints else ('team_not_in_game_minutes' if stints else 'team_unavailable')
            output.append({'season': r['season'], 'salary_name': r['salary_name'], 'salary_team': r['salary_team'],
                           'nba_id': pid, 'nba_name': name, 'identity_evidence': url,
                           'team_evidence': team_check, 'status': 'alias_documented_salary_row_not_certified'})
    with OUT.open('x', newline='', encoding='utf8') as f:
        w = csv.DictWriter(f, fieldnames=output[0].keys())
        w.writeheader()
        w.writerows(output)
    print('Additional alias rows:', len(output), 'team evidence:', dict(Counter(r['team_evidence'] for r in output)))


if __name__ == '__main__':
    main()
