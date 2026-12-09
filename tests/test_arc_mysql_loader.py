"""Small checks for SQL literal safety and malformed numeric data."""
from decimal import InvalidOperation
import unittest

from src.load_arc_mysql import number, sql_text


class ArcMySQLLoaderTests(unittest.TestCase):
    def test_untrusted_text_is_encoded_as_utf8_hex(self):
        # SQL metacharacters and non-ASCII names are never inserted as SQL syntax.
        self.assertEqual(sql_text("O'Neil\\ć"), "CONVERT(X'4f274e65696c5cc487' USING utf8mb4)")

    def test_bad_numbers_are_rejected(self):
        for value in ('NaN', 'Infinity', '1; DROP TABLE arc_player'):
            with self.subTest(value=value), self.assertRaises((ValueError, InvalidOperation)):
                number(value)


if __name__ == '__main__':
    unittest.main()
