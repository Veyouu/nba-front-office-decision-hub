import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from src.clean import clean, read_rows, STATS_FIELDS, SALARY_FIELDS

ROOT = Path(__file__).resolve().parents[1]


class CleaningTests(unittest.TestCase):
    def setUp(self):
        self.stats = read_rows(ROOT / 'data/sample/stats.csv', STATS_FIELDS)
        self.salary = read_rows(ROOT / 'data/sample/salaries.csv', SALARY_FIELDS)

    def test_join_preserves_rows_and_reports_missing_and_unmatched(self):
        result, report = clean(self.stats, self.salary)
        self.assertEqual(len(result), 3)
        self.assertAlmostEqual(result[0]['salary_share'], 0.05)
        self.assertEqual(result[1]['salary_share'], '')
        self.assertEqual(report['missing_salary_keys'], [['S02', '2024'], ['S03', '2024']])
        self.assertEqual(report['salary_only_keys'], [['S04', '2024']])

    def test_duplicate_trade_stints_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duplicate player-season'):
            clean(self.stats + [dict(self.stats[0], team_id='T02')], self.salary)

    def test_invalid_cap_is_rejected(self):
        self.salary[0]['cap_usd'] = '0'
        with self.assertRaisesRegex(ValueError, 'cap_usd'):
            clean(self.stats, self.salary)

    def test_sample_cannot_flow_to_real_output(self):
        with tempfile.TemporaryDirectory() as temp:
            cmd = [sys.executable, 'src/clean.py', '--stats', 'data/sample/stats.csv',
                   '--salaries', 'data/sample/salaries.csv', '--output', str(Path(temp) / 'out')]
            result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('sample paths require --sample', result.stderr)

    def test_existing_output_is_not_overwritten(self):
        with tempfile.TemporaryDirectory(dir=ROOT / 'data/sample') as temp:
            cmd = [sys.executable, 'src/clean.py', '--sample', '--stats', 'data/sample/stats.csv',
                   '--salaries', 'data/sample/salaries.csv', '--output', temp]
            result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((Path(temp) / 'player_season.csv').exists())


if __name__ == '__main__':
    unittest.main()
