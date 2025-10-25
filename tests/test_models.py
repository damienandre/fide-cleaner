"""
Unit tests for models module.
"""

import unittest
from datetime import date

from fide_cleaner.models import Tournament, Player, Round


class TestModels(unittest.TestCase):
    """Test data model classes."""

    def test_round_creation(self):
        """Test Round dataclass creation."""
        round_obj = Round(opponent_starting_rank=5, color="w", result="1")
        self.assertEqual(round_obj.opponent_starting_rank, 5)
        self.assertEqual(round_obj.color, "w")
        self.assertEqual(round_obj.result, "1")

    def test_player_creation(self):
        """Test Player dataclass creation."""
        player = Player(
            starting_rank=1,
            sex="m",
            title="GM",
            name="Test Player",
            rating=2500,
            federation="USA",
            fide_number="12345678",
            birth_date=date(1990, 1, 1),
            points=5.0,
            rank=1,
            rounds=[],
            new_starting_rank=1,
            new_rank=1,
        )
        self.assertEqual(player.name, "Test Player")
        self.assertEqual(player.rating, 2500)
        self.assertFalse(player.removed)

    def test_tournament_creation(self):
        """Test Tournament dataclass creation."""
        tournament = Tournament()
        self.assertEqual(tournament.tournament_name, "")
        self.assertEqual(tournament.number_players, 0)
        self.assertIsNone(tournament.players)


if __name__ == "__main__":
    unittest.main()
