"""Game comparison behavior using invented records, not NBA findings."""
import unittest
from src.compare_dunkapi_schedule import compare


class DunkComparisonTests(unittest.TestCase):
    def setUp(self):
        self.dunk = {'league':'nba','season':'2026','stage':'regular','date':'2026-01-01',
                     'home_team':'Boston Celtics','away_team':'Brooklyn Nets',
                     'home_score':'100','away_score':'90','venue':'Example Arena','neutral_site':'f'}
        self.schedule = {'season':'2026','game_date':'2026-01-01','home_abbreviation':'BOS',
                         'away_abbreviation':'BKN','home_score':'100','away_score':'90',
                         'venue_full_name':'Example Arena','neutral_site':'false'}

    def test_matching_and_disagreement(self):
        _, summary = compare([self.dunk], [self.schedule])
        self.assertEqual(summary['strict_game_candidates'], 1)
        self.assertEqual(summary['neutral_flag_disagreements'], 0)
        other = dict(self.schedule, neutral_site='true', venue_full_name='Other Arena')
        _, summary = compare([self.dunk], [other])
        self.assertEqual((summary['neutral_flag_disagreements'], summary['venue_text_differences']), (1, 1))

    def test_duplicate_and_unknown_flags_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate sample'):
            compare([self.dunk, self.dunk], [self.schedule])
        with self.assertRaisesRegex(ValueError, 'neutral-site'):
            compare([dict(self.dunk, neutral_site='')], [self.schedule])

    def test_different_score_is_not_joined(self):
        _, summary = compare([self.dunk], [dict(self.schedule, home_score='101')])
        self.assertEqual((summary['strict_game_candidates'], summary['unmatched_dunk'],
                          summary['unmatched_schedule']), (0, 1, 1))


if __name__ == '__main__':
    unittest.main()
