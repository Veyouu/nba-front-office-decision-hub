"""Flag unusual venues and preserve independent evidence without silently changing source rows."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

QUEUE = Path('data/processed/venue/game_venue_review_v3.csv')
OUT = Path('data/processed/venue/venue_outlier_review.csv')

# Manually researched official game accounts. These annotations preserve the
# source's venue and provide a cited correction for review, not an automatic join.
OFFICIAL = {
    '0021900848': ('Moda Center', 'Portland', 'https://www.nba.com/pistons/features/final-swing-goes-portlands-way-pistons-come-back-19-down-lead-then-lose'),
    '0021900863': ('Chase Center', 'San Francisco', 'https://www.nba.com/game/sac-vs-gsw-0021900863'),
    '0021900886': ('Staples Center', 'Los Angeles', 'https://www.nba.com/game/den-vs-lac-0021900886'),
    '0021900888': ('State Farm Arena', 'Atlanta', 'https://www.nba.com/blazers/news/road-trip-gets-worse-loss-atlanta'),
    '0021900891': ('FedExForum', 'Memphis', 'https://www.nba.com/grizzlies/news/postgame/lal-200229'),
    '0021900894': ('Talking Stick Resort Arena', 'Phoenix', 'https://www.nba.com/game/gsw-vs-phx-0021900894/box-score'),
    '0022000523': ('Amalie Arena', 'Tampa', 'https://www.nba.com/game/chi-vs-tor-0022000523'),
}


def main():
    with QUEUE.open(newline='', encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    frequencies = defaultdict(Counter)
    for r in rows:
        if r['hib_neutral'] == '0' and r['espn_neutral'] == 'false':
            frequencies[(r['season'], r['home'])][(r['venue_id'], r['venue_name'], r['venue_city'])] += 1
    out = []
    for r in rows:
        if r['hib_neutral'] != '0' or r['espn_neutral'] != 'false':
            continue
        most_common, count = frequencies[(r['season'], r['home'])].most_common(1)[0]
        if r['venue_id'] == most_common[0]:
            continue
        official = OFFICIAL.get(r['nba_game_id'], ('', '', ''))
        out.append({'season': r['season'], 'nba_game_id': r['nba_game_id'], 'date': r['date'],
                    'home': r['home'], 'away': r['away'], 'source_venue': r['venue_name'],
                    'source_city': r['venue_city'], 'modal_home_venue': most_common[1],
                    'modal_home_venue_count': count, 'official_venue': official[0],
                    'official_city': official[1], 'official_evidence': official[2],
                    'status': 'source_venue_contradicted' if official[2] else 'unusual_venue_needs_review'})
    with OUT.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=out[0].keys())
        writer.writeheader()
        writer.writerows(out)
    print('Flagged non-neutral venue outliers:', len(out))
    print('Statuses:', dict(Counter(r['status'] for r in out)))
    print('Created', OUT)


if __name__ == '__main__':
    main()
