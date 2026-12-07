"""Invented inputs for code tests only; not player, contract or game data."""
import numpy as np


def player_rows():
    rng = np.random.default_rng(41)
    rows = []
    for season in range(2019, 2023):
        for player in range(40):
            perf = rng.normal(0, 1)
            age = 21 + (player % 13) + season - 2019
            minutes = int(rng.integers(600, 2600))
            position = ['G', 'F', 'C'][player % 3]
            share = max(0.001, 0.03 + 0.006*perf + 0.001*age + 0.000005*minutes + rng.normal(0, 0.006))
            rows.append({'player_id': f'TEST{player:02}', 'season': str(season),
                         'performance': str(perf), 'age': str(age), 'minutes': str(minutes),
                         'position': position, 'salary_share': str(share),
                         'contract_type': ['rookie_scale', 'other'][player % 2]})
    return rows


def game_rows():
    rng = np.random.default_rng(84)
    rows = []
    for game in range(120):
        margin = int(rng.integers(1, 31)) * (1 if rng.random() < 0.5 else -1)
        for side in range(2):
            rows.append({'game_id': f'TEST{game:03}', 'season': str(2020 + game % 3),
                         'margin': margin if side == 0 else -margin, 'home': 1-side,
                         'back_to_back': int(rng.random() < 0.2),
                         'three_in_four': int(rng.random() < 0.3),
                         'four_in_six': int(rng.random() < 0.3),
                         'travel_1000_miles': float(rng.random()*2),
                         'timezone_abs_hours': float(rng.integers(0, 4)),
                         'altitude_1000_m': float(rng.random()*2),
                         'pregame_opponent_strength': float(rng.normal())})
    return rows
