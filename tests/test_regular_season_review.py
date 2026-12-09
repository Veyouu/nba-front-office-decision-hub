"""Test explicit Cup-final filtering with invented game IDs."""
import unittest
from src.review_regular_season import CUP_FINALS, filter_schedule


class RegularSeasonReviewTests(unittest.TestCase):
    def setUp(self):
        self.finals = [{'game_id': game_id, 'season': season} for game_id, season in CUP_FINALS.items()]
        self.regular = {'game_id': 'SYNTHETIC_GAME', 'season': '2024'}

    def test_excludes_only_documented_finals(self):
        kept, removed = filter_schedule(self.finals + [self.regular])
        self.assertEqual(kept, [self.regular])
        self.assertEqual(removed, set(CUP_FINALS))

    def test_missing_final_or_duplicate_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'each documented Cup final'):
            filter_schedule(self.finals[1:])
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            filter_schedule(self.finals + [self.regular, self.regular])

    def test_final_in_wrong_season_is_rejected(self):
        rows = [dict(row) for row in self.finals]
        rows[0]['season'] = '2019'
        with self.assertRaisesRegex(ValueError, 'Unexpected season'):
            filter_schedule(rows)


if __name__ == '__main__':
    unittest.main()
