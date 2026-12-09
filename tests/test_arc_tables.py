"""Integration checks for the real ARC export, with source-dependent skips."""
import csv
from pathlib import Path
import tempfile
import unittest

from src.build_arc_tables import create_tables
from src.validate_arc_tables import validate

SOURCE = Path('data/raw/luma/arc_v2_season_boards.csv')


@unittest.skipUnless(SOURCE.exists(), 'Frozen ARC source is not available locally')
class ArcExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        for name, (fields, rows) in create_tables(SOURCE).items():
            with (self.folder / name).open('w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)

    def test_real_snapshot_reconciles(self):
        result = validate(SOURCE, self.folder)
        self.assertEqual((result['fact_rows'], result['players'], result['seasons']), (3179, 864, 8))
        self.assertEqual(result['qualified_rows'], 2991)

    def test_changed_fact_is_rejected(self):
        path = self.folder / 'arc_player_season.csv'
        with path.open(encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            fields, rows = reader.fieldnames, list(reader)
        rows[0]['arc_per_100'] = '999'
        with path.open('w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        with self.assertRaisesRegex(ValueError, 'differs from source'):
            validate(SOURCE, self.folder)

    def test_orphan_dimension_is_rejected(self):
        path = self.folder / 'arc_player.csv'
        with path.open(encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            fields, rows = reader.fieldnames, list(reader)
        with path.open('w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows[1:])
        with self.assertRaisesRegex(ValueError, 'Player dimension'):
            validate(SOURCE, self.folder)


if __name__ == '__main__':
    unittest.main()
