"""Compare the 2025-26 DunkAPI sample with the local ESPN schedule review.

Results are diagnostic candidates, not independently verified game identities
or permission to redistribute either source dataset.
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

TEAM = {
    'Atlanta Hawks':'ATL', 'Boston Celtics':'BOS', 'Brooklyn Nets':'BKN',
    'Charlotte Hornets':'CHA', 'Chicago Bulls':'CHI', 'Cleveland Cavaliers':'CLE',
    'Dallas Mavericks':'DAL', 'Denver Nuggets':'DEN', 'Detroit Pistons':'DET',
    'Golden State Warriors':'GS', 'Houston Rockets':'HOU', 'Indiana Pacers':'IND',
    'LA Clippers':'LAC', 'Los Angeles Lakers':'LAL', 'Memphis Grizzlies':'MEM',
    'Miami Heat':'MIA', 'Milwaukee Bucks':'MIL', 'Minnesota Timberwolves':'MIN',
    'New Orleans Pelicans':'NO', 'New York Knicks':'NY', 'Oklahoma City Thunder':'OKC',
    'Orlando Magic':'ORL', 'Philadelphia 76ers':'PHI', 'Phoenix Suns':'PHX',
    'Portland Trail Blazers':'POR', 'Sacramento Kings':'SAC', 'San Antonio Spurs':'SA',
    'Toronto Raptors':'TOR', 'Utah Jazz':'UTAH', 'Washington Wizards':'WSH',
}


def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def game_key(row, source):
    if source == 'dunk':
        return (row['date'], TEAM[row['home_team']], TEAM[row['away_team']],
                row['home_score'], row['away_score'])
    return (row['game_date'], row['home_abbreviation'], row['away_abbreviation'],
            row['home_score'], row['away_score'])


def compare(dunk_rows, schedule_rows):
    a = [r for r in dunk_rows if r['league'] == 'nba' and r['season'] == '2026' and r['stage'] == 'regular']
    b = [r for r in schedule_rows if r['season'] == '2026']
    index = {}
    for row in b:
        key = game_key(row, 'schedule')
        if key in index:
            raise ValueError(f'Duplicate schedule game key: {key}')
        index[key] = row
    seen = set()
    results = []
    for row in a:
        key = game_key(row, 'dunk')
        if key in seen:
            raise ValueError(f'Duplicate sample game key: {key}')
        seen.add(key)
        other = index.get(key)
        if other is None:
            results.append({'date': row['date'], 'home': TEAM[row['home_team']],
                            'away': TEAM[row['away_team']], 'match': 'unmatched',
                            'dunk_venue': row['venue'], 'schedule_venue': '',
                            'dunk_neutral': row['neutral_site'], 'schedule_neutral': ''})
            continue
        results.append({'date': row['date'], 'home': TEAM[row['home_team']],
                        'away': TEAM[row['away_team']], 'match': 'strict_candidate',
                        'dunk_venue': row['venue'], 'schedule_venue': other['venue_full_name'],
                        'dunk_neutral': row['neutral_site'], 'schedule_neutral': other['neutral_site']})
    unmatched_schedule = len(set(index) - seen)
    strict = [r for r in results if r['match'] == 'strict_candidate']
    for r in strict:
        if r['dunk_neutral'].lower() not in ('t', 'f') or r['schedule_neutral'].lower() not in ('true', 'false'):
            raise ValueError('Unrecognized or missing neutral-site flag')
    neutral_mismatches = sum((r['dunk_neutral'].lower() == 't') != (r['schedule_neutral'].lower() == 'true') for r in strict)
    venue_mismatches = sum(r['dunk_venue'].casefold().strip() != r['schedule_venue'].casefold().strip() for r in strict)
    summary = {'dunk_all_stages': dict(sorted(Counter(r['stage'] for r in dunk_rows).items())),
               'dunk_regular': len(a), 'schedule_regular': len(b), 'strict_game_candidates': len(strict),
               'unmatched_dunk': len(a)-len(strict), 'unmatched_schedule': unmatched_schedule,
               'neutral_flag_disagreements': neutral_mismatches, 'venue_text_differences': venue_mismatches,
               'status': 'Diagnostic only: names may have changed; source dependence and rights require review.'}
    return results, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dunk', type=Path, default=Path('data/raw/dunkapi/nba_2026_games.csv'))
    parser.add_argument('--schedule', type=Path, default=Path('data/processed/venue/regular_season_review.csv'))
    parser.add_argument('--output', type=Path, default=Path('data/processed/venue/dunkapi_2026_comparison.csv'))
    parser.add_argument('--summary', type=Path, default=Path('data/processed/venue/dunkapi_2026_summary.json'))
    args = parser.parse_args()
    results, summary = compare(read(args.dunk), read(args.schedule))
    if args.output.exists() or args.summary.exists():
        raise FileExistsError('Outputs already exist; choose new paths')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['date','home','away','match','dunk_venue','schedule_venue','dunk_neutral','schedule_neutral'])
        writer.writeheader()
        writer.writerows(results)
    with args.summary.open('x', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)
        f.write('\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
