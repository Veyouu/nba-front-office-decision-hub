"""Find exact name-and-city venue leads in a historical HIFLD mirror.

No result is an approved venue, coordinate, neutral-site, or game join. The
mirror's provenance, accuracy and historical coverage must be assessed.
"""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

SOURCE = Path('data/raw/hifld/major_sport_venues_2021_mirror.json')
SCHEDULE = Path('data/processed/venue/regular_season_review.csv')
OUTPUT = Path('data/processed/venue/hifld_exact_venue_candidates.csv')


def norm(value):
    return ' '.join((value or '').casefold().split())


def main():
    data = json.loads(SOURCE.read_text(encoding='utf-8'))
    if 'error' in data or data.get('exceededTransferLimit') or not data.get('features'):
        raise ValueError('Venue response is empty, truncated, or an API error')
    index = defaultdict(list)
    for feature in data['features']:
        row = feature['attributes']
        city = norm(row.get('CITY'))
        for field in ('NAME', 'NAME2', 'NAME3', 'FORMERNM'):
            name = norm(row.get(field))
            if city and name and name not in ('not available', 'null'):
                index[(name, city)].append(row)
    counts = Counter()
    with SCHEDULE.open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            counts[(r['venue_full_name'], r['venue_address_city'], r['venue_address_state'])] += 1
    result = []
    for (name, city, state), games in sorted(counts.items()):
        candidates = {r['OBJECTID_1']: r for r in index.get((norm(name), norm(city)), [])}
        if len(candidates) == 1:
            found = next(iter(candidates.values()))
            result.append({'source_venue':name, 'source_city':city, 'source_state':state,
                           'schedule_games':games, 'hifld_id':found['OBJECTID_1'],
                           'hifld_name':found['NAME'], 'hifld_city':found['CITY'],
                           'latitude_candidate':found['LATITUDE'], 'longitude_candidate':found['LONGITUDE'],
                           'status':'exact_name_city_candidate_not_verified'})
        else:
            result.append({'source_venue':name, 'source_city':city, 'source_state':state,
                           'schedule_games':games, 'hifld_id':'', 'hifld_name':'', 'hifld_city':'',
                           'latitude_candidate':'', 'longitude_candidate':'',
                           'status':'ambiguous' if candidates else 'no_exact_candidate'})
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['source_venue','source_city','source_state','schedule_games','hifld_id','hifld_name','hifld_city','latitude_candidate','longitude_candidate','status'])
        writer.writeheader(); writer.writerows(result)
    print('Distinct schedule venue/name/city/state combinations:', len(result))
    print('Candidate statuses:', dict(Counter(r['status'] for r in result)))
    print('Not approved for travel modeling; historical and source venues require independent validation.')


if __name__ == '__main__':
    main()
