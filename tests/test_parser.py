"""
Unit tests for parser module.
"""

import unittest
from datetime import date

from fide_cleaner.models import Tournament
from fide_cleaner.parser import parse_date, parse_round_date


class TestDateParsing(unittest.TestCase):
    """Test date parsing functions."""

    def test_parse_date_full_format(self):
        """Test parsing a date in YYYY/MM/DD format."""
        result = parse_date("2024/12/25")
        expected = date(2024, 12, 25)
        self.assertEqual(result, expected)

    def test_parse_round_date(self):
        """Test parsing a round date in YY/MM/DD format."""
        result = parse_round_date("24/12/25")
        expected = date(2024, 12, 25)
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
