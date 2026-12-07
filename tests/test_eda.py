import csv
import json
from pathlib import Path
import unittest
from src.eda import report_text, summarize

ROOT = Path(__file__).resolve().parents[1]


class EdaTests(unittest.TestCase):
    def setUp(self):
        with (ROOT / 'data/sample/example_output/player_season.csv').open(newline='') as f:
            self.rows = list(csv.DictReader(f))
        self.quality = json.loads((ROOT / 'data/sample/example_output/quality_report.json').read_text())

    def test_descriptive_summary_preserves_missing_salary(self):
        summary = summarize(self.rows, self.quality)
        season = summary['seasons'][0]
        self.assertEqual(season['rows'], 3)
        self.assertEqual(season['metrics']['salary_share']['n'], 1)
        self.assertEqual(season['metrics']['salary_share']['missing'], 2)
        self.assertAlmostEqual(season['metrics']['salary_share']['median'], 0.05)
        self.assertIn('SYNTHETIC TEST DATA', report_text(summary, True))

    def test_wrong_quality_report_rejected(self):
        quality = dict(self.quality, output_rows=100)
        with self.assertRaisesRegex(ValueError, 'row counts'):
            summarize(self.rows, quality)

    def test_duplicate_player_season_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            summarize(self.rows + [self.rows[0]], self.quality)


if __name__ == '__main__':
    unittest.main()
