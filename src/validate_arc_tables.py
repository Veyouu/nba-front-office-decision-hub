"""Independently reconcile every ARC extract record to its source snapshot."""
import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path

EXPECTED_HASH = 'e11bc4d54bc50357bcc90e769d1172f9610d35e7b3b9d2a9a76259766927ecf7'
EXPECTED_SEASONS = {f'{year}-{(year + 1) % 100:02}' for year in range(2018, 2026)}


def read(path):
    with path.open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle))


def validate(source, folder):
    if hashlib.sha256(source.read_bytes()).hexdigest() != EXPECTED_HASH:
        raise ValueError('Unexpected source checksum')
    raw = [r for r in read(source) if r['window_years'] == '1' and r['season'] in EXPECTED_SEASONS]
    fact = read(folder / 'arc_player_season.csv')
    players = read(folder / 'arc_player.csv')
    seasons = read(folder / 'arc_season.csv')
    expected = {(r['season'], r['pid']): r for r in raw}
    actual = {(r['season'], r['player_id']): r for r in fact}
    if len(expected) != len(raw) or len(actual) != len(fact) or expected.keys() != actual.keys():
        raise ValueError('Fact player-season keys do not match source uniquely')
    mapping = {'source_team': 'team', 'games': 'gp', 'arc_per_100': 'arc',
               'impact_per_100': 'impact', 'offense_per_100': 'O',
               'defense_per_100': 'D', 'source_rank': 'rank'}
    for key, row in actual.items():
        original = expected[key]
        for output_field, source_field in mapping.items():
            if row[output_field] != original[source_field]:
                raise ValueError(f'{key}: {output_field} differs from source')
        if row['qualified'] != original['qualified'].lower() or row['model_version'] != 'ARC v2':
            raise ValueError(f'{key}: qualification or model version differs')
    player_map = {r['player_id']: r['player_name'] for r in players}
    if len(player_map) != len(players) or player_map != {r['pid']: r['name'] for r in raw}:
        raise ValueError('Player dimension does not match source')
    season_map = {r['season']: r['season_start_year'] for r in seasons}
    if len(season_map) != len(seasons) or season_map != {s: s[:4] for s in EXPECTED_SEASONS}:
        raise ValueError('Season dimension does not match expected keys')
    if set(r['season'] for r in raw) != EXPECTED_SEASONS:
        raise ValueError('Source has missing seasons')
    return {'fact_rows': len(fact), 'players': len(players), 'seasons': len(seasons),
            'qualified_rows': sum(r['qualified'] == 'true' for r in fact),
            'rows_by_season': dict(sorted(Counter(r['season'] for r in fact).items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=Path('data/raw/luma/arc_v2_season_boards.csv'))
    parser.add_argument('--folder', type=Path, default=Path('data/powerbi'))
    args = parser.parse_args()
    import json
    print(json.dumps(validate(args.source, args.folder), indent=2))


if __name__ == '__main__':
    main()
