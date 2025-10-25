"""
Unit tests for core module.
"""

import unittest
from datetime import date

from fide_cleaner.models import Tournament, Player, Round
from fide_cleaner.core import (
    remove_player,
    reassign_ranks,
    reassign_starting_ranks,
)


class TestPlayerRemoval(unittest.TestCase):
    """Test player removal functionality."""

    def setUp(self):
        """Set up test fixtures."""
        self.tournament = Tournament()
        self.tournament.number_players = 3
        self.tournament.number_rated_players = 3
        self.tournament.players = {}

        # Create test players
        for i in range(1, 4):
            player = Player(
                starting_rank=i,
                sex="m",
                title="",
                name=f"Player {i}",
                rating=1500 + i * 100,
                federation="BEL",
                fide_number=f"10000{i}",
                birth_date=date(1990, 1, 1),
                points=0.0,
                rank=i,
                rounds=[],
                new_starting_rank=i,
                new_rank=i,
            )
            self.tournament.players[i] = player

    def test_reassign_ranks(self):
        """Test that ranks are correctly reassigned after removal."""
        reassign_ranks(2, self.tournament)
        # Player 3 should have rank decreased by 1
        self.assertEqual(self.tournament.players[3].new_rank, 2)
        # Player 1 should remain unchanged
        self.assertEqual(self.tournament.players[1].new_rank, 1)

    def test_reassign_starting_ranks(self):
        """Test that starting ranks are correctly reassigned."""
        reassign_starting_ranks(2, self.tournament)
        # Player 3 should have starting rank decreased by 1
        self.assertEqual(self.tournament.players[3].new_starting_rank, 2)
        # Player 1 should remain unchanged
        self.assertEqual(self.tournament.players[1].new_starting_rank, 1)


if __name__ == "__main__":
    unittest.main()
