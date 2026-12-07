"""Prepare a real, license-attributed ARC-only table for a Power BI prototype."""
import csv
import hashlib
from pathlib import Path

SOURCE = Path('data/raw/luma/arc_v2_season_boards.csv')
DEST = Path('data/processed/luma_powerbi/arc_v2_player_season.csv')
SHA256 = 'e11bc4d54bc50357bcc90e769d1172f9610d35e7b3b9d2a9a76259766927ecf7'
SEASONS = [f'{y}-{(y + 1) % 100:02}' for y in range(2018, 2026)]
FIELDS = ['season', 'player_id', 'player_name', 'source_team', 'games',
          'arc_per_100', 'impact_per_100', 'offense_per_100', 'defense_per_100',
          'qualified', 'source_rank', 'model_version']


def main():
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SHA256:
        raise ValueError('Unexpected LUMA source checksum')
    with SOURCE.open(newline='', encoding='utf8') as f:
        rows = [r for r in csv.DictReader(f) if r['season'] in SEASONS and r['window_years'] == '1']
    if set(r['season'] for r in rows) != set(SEASONS):
        raise ValueError('Expected all eight seasons')
    keys = {(r['season'], r['pid']) for r in rows}
    if len(keys) != len(rows):
        raise ValueError('Duplicate player-season IDs')
    output = []
    for r in rows:
        if r['qualified'] not in ('True', 'False'):
            raise ValueError('Invalid publisher qualification flag')
        # Parse to validate numbers; preserve original source representations.
        if int(r['gp']) < 0 or int(r['rank']) < 1:
            raise ValueError('Invalid game count or rank')
        for field in ('arc', 'impact', 'O', 'D'):
            float(r[field])
        output.append(dict(season=r['season'], player_id=r['pid'], player_name=r['name'],
                           source_team=r['team'], games=r['gp'], arc_per_100=r['arc'],
                           impact_per_100=r['impact'], offense_per_100=r['O'],
                           defense_per_100=r['D'], qualified=r['qualified'].lower(),
                           source_rank=r['rank'], model_version='ARC v2'))
    DEST.parent.mkdir(parents=True, exist_ok=True)
    with DEST.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(output)
    print('Wrote', len(output), 'real player-season rows to', DEST)


if __name__ == '__main__':
    main()
