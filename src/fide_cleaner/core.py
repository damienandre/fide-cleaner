"""
Core business logic for player removal and tournament manipulation.
"""

from logzero import logger

from .models import Tournament


def remove_player(player_to_remove_rank: int, tournament: Tournament):
    """Remove a player from the tournament and update all related data.

    Args:
        player_to_remove_rank (int): The starting rank of the player to remove.
        tournament (Tournament): The tournament object to modify.
    """
    player_to_remove = tournament.players[player_to_remove_rank]
    player_to_remove.removed = True
    player_to_remove.new_rank = 0
    player_to_remove.new_starting_rank = 0

    reassign_ranks(player_to_remove.rank, tournament)
    reassign_starting_ranks(player_to_remove.starting_rank, tournament)
    delete_removed_player_pairings(player_to_remove.starting_rank, tournament)
    adapt_number_players(player_to_remove.rating, tournament)


def reassign_ranks(player_to_remove_rank: int, tournament: Tournament):
    """Reassign ranks after a player is removed.

    Args:
        player_to_remove_rank (int): The rank of the removed player.
        tournament (Tournament): The tournament object to modify.
    """
    for _, player in tournament.players.items():
        if player.rank > player_to_remove_rank:
            player.new_rank = player.new_rank - 1


def reassign_starting_ranks(
    player_to_remove_starting_rank: int, tournament: Tournament
):
    """Reassign starting ranks after a player is removed.

    Args:
        player_to_remove_starting_rank (int): The starting rank of the removed player.
        tournament (Tournament): The tournament object to modify.
    """
    for _, player in tournament.players.items():
        if player.starting_rank > player_to_remove_starting_rank:
            player.new_starting_rank = player.new_starting_rank - 1


def delete_removed_player_pairings(
    player_to_remove_starting_rank: int, tournament: Tournament
):
    """Delete pairings against the removed player and adjust points.

    Args:
        player_to_remove_starting_rank (int): The starting rank of the removed player.
        tournament (Tournament): The tournament object to modify.
    """
    logger.info(f"{player_to_remove_starting_rank=}")
    for _, player in tournament.players.items():
        for round in player.rounds:
            if round.opponent_starting_rank == player_to_remove_starting_rank:
                logger.info(f"{player.starting_rank=} {round.result=} {player.points=}")
                match round.result:
                    case "1" | "+":
                        player.points -= 1
                    case "=":
                        player.points -= 0.5
                logger.info(f"{player.points=}")
                round.opponent_starting_rank = 0
                round.color = "-"
                round.result = "Z"


def adapt_number_players(player_to_remove_fide_rating: int, tournament: Tournament):
    """Update the tournament player counts after removing a player.

    Args:
        player_to_remove_fide_rating (int): The FIDE rating of the removed player.
        tournament (Tournament): The tournament object to modify.
    """
    tournament.number_players -= 1
    if player_to_remove_fide_rating > 0:
        tournament.number_rated_players -= 1
