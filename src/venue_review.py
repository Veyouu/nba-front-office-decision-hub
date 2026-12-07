"""Create a conservative game-to-venue review queue from two source extracts."""
import csv
import argparse
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

SOURCES = [Path('data/raw/hoopr/schedule_parts/regular_2020_2026_selected_fields.csv'),
           Path('data/raw/hoopr/nba_games_partial_lines_80001_82000.csv')]
GAMES = Path('data/raw/luma/hib_games.csv')
OUT = Path('data/processed/venue/game_venue_review_v2.csv')
TEAMS = set('ATL BOS BKN CHA CHI CLE DAL DEN DET GS HOU IND LAC LAL MEM MIA MIL MIN NO NY OKC ORL PHI PHX POR SAC SA TOR UTAH WSH'.split())
ALIASES = {'GS': 'GSW', 'NO': 'NOP', 'NY': 'NYK', 'SA': 'SAS', 'UTAH': 'UTA', 'WSH': 'WAS'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--parquet-extract', action='store_true',
                        help='use the independently parsed season files and write a separate v3 queue')
    args = parser.parse_args()
    sources = [Path('data/processed/venue/parquet_schedule_selected.csv')] if args.parquet_extract else SOURCES
    output_path = Path('data/processed/venue/game_venue_review_v3.csv') if args.parquet_extract else OUT
    candidates = defaultdict(list)
    relaxed = defaultdict(list)
    counts = Counter()
    for path in sources:
        with path.open(newline='', encoding='utf8') as f:
            for r in csv.DictReader(f):
                if r['season'] not in {str(y) for y in range(2020, 2027)} or r['season_type'] != '2':
                    continue
                if r['home_abbreviation'] not in TEAMS or r['away_abbreviation'] not in TEAMS:
                    continue
                if r['status_type_completed'].lower() != 'true':
                    continue
                season = f"{int(r['season'])-1}-{r['season'][-2:]}"
                key = (season, r['game_date'], ALIASES.get(r['home_abbreviation'], r['home_abbreviation']),
                       ALIASES.get(r['away_abbreviation'], r['away_abbreviation']), r['home_score'], r['away_score'])
                candidates[key].append(r)
                team_scores = tuple(sorted(((key[2], key[4]), (key[3], key[5]))))
                relaxed[(season, team_scores)].append(r)
                counts[season] += 1
    output = []
    with GAMES.open(newline='', encoding='utf8') as f:
        for g in csv.DictReader(f):
            key = (g['season'], g['date'], g['home'], g['away'], g['home_pts'], g['away_pts'])
            matches = candidates[key]
            status = 'candidate_needs_review' if len(matches) == 1 else ('ambiguous' if matches else 'unmatched')
            if not matches:
                relaxed_key = (g['season'], tuple(sorted(((g['home'], g['home_pts']), (g['away'], g['away_pts'])))))
                nearby = [x for x in relaxed[relaxed_key]
                          if abs((date.fromisoformat(x['game_date']) - date.fromisoformat(g['date'])).days) <= 1]
                if len(nearby) == 1:
                    matches = nearby
                    status = 'relaxed_candidate_needs_review'
                elif nearby:
                    status = 'ambiguous'
            r = matches[0] if len(matches) == 1 else {}
            neutral = r.get('neutral_site', '').lower()
            agrees = ('yes' if (neutral == 'true') == (g['neutral'] == '1') else 'no') if r else ''
            output.append({'season': g['season'], 'nba_game_id': g['game_id'], 'date': g['date'],
                           'home': g['home'], 'away': g['away'], 'espn_game_id': r.get('game_id', ''),
                           'espn_date': r.get('game_date', ''), 'espn_home': r.get('home_abbreviation', ''),
                           'espn_away': r.get('away_abbreviation', ''),
                           'venue_id': r.get('venue_id', ''), 'venue_name': r.get('venue_full_name', ''),
                           'venue_city': r.get('venue_address_city', ''), 'venue_state': r.get('venue_address_state', ''),
                           'hib_neutral': g['neutral'], 'espn_neutral': neutral, 'neutral_agrees': agrees,
                           'status': status})
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=output[0].keys())
        writer.writeheader()
        writer.writerows(output)
    print('ESPN completed NBA-team rows by season:', dict(sorted(counts.items())))
    print('Review status by season:')
    for k, n in sorted(Counter((r['season'], r['status'], r['neutral_agrees'], bool(r['venue_name'])) for r in output).items()):
        print(*k, n)
    print('Created', output_path, '; candidates are not approved venue joins.')


if __name__ == '__main__':
    main()
