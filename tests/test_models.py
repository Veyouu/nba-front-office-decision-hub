import unittest

from data.sample.model_fixtures import game_rows, player_rows
from src.models.fatigue import fit_fatigue
from src.models.value_backtest import backtest


class ModelTests(unittest.TestCase):
    def test_folds_use_only_earlier_salary_training(self):
        result = backtest(player_rows())
        self.assertTrue(result['folds'])
        for fold in result['folds']:
            self.assertLess(fold['training_latest_season'], fold['season_n'])
            self.assertEqual(fold['selected_count'], fold['selected_with_outcome'] + fold['selected_missing_outcome'])
            self.assertGreaterEqual(fold['selected_hit_rate'], 0)
            self.assertLessEqual(fold['selected_hit_rate'], 1)

    def test_future_outcomes_cannot_change_selection(self):
        rows = player_rows()
        before = backtest(rows)['folds'][0]
        for row in rows:
            if row['season'] == str(before['season_n'] + 1):
                row['salary_share'] = str(float(row['salary_share']) * 2)
        after = backtest(rows)['folds'][0]
        self.assertEqual(before['selected_ids'], after['selected_ids'])
        self.assertEqual(before['mae_salary_share'], after['mae_salary_share'])

    def test_missing_next_season_is_reported(self):
        rows = player_rows()
        baseline = backtest(rows)['folds'][0]
        selected_id = baseline['selected_ids'][0]
        rows = [r for r in rows if not (r['player_id'] == selected_id and r['season'] == str(baseline['season_n'] + 1))]
        fold = backtest(rows)['folds'][0]
        self.assertEqual(fold['selected_missing_outcome'], 1)

    def test_reject_duplicate_player_season(self):
        rows = player_rows()
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            backtest(rows + [rows[0]])

    def test_fatigue_effects_and_intervals_on_synthetic_games(self):
        result = fit_fatigue(game_rows())
        self.assertEqual(result['complete_rows'], 240)
        self.assertEqual(result['game_clusters'], 120)
        for table in ('margin_points', 'win_odds_ratio'):
            for row in result[table]:
                self.assertLessEqual(row['ci_low'], row['estimate'])
                self.assertLessEqual(row['estimate'], row['ci_high'])

    def test_fatigue_rejects_ties(self):
        rows = game_rows()
        rows[0]['margin'] = 0
        with self.assertRaisesRegex(ValueError, 'Tied'):
            fit_fatigue(rows)


if __name__ == '__main__':
    unittest.main()
