"""
Writer functions for FIDE tournament files.
"""

from .models import Player, Round, Tournament


def write_cleaned_file(filename: str, tournament: Tournament):
    """Writes the cleaned file on basis of the tournament object.

    Args:
        filename (str): The path where the cleaned file should be written.
        tournament (Tournament): The tournament object containing the data to write.
    """
    with open(filename, encoding="latin-1", mode="w") as file:
        file.write(f"012 {tournament.tournament_name}\r\n")
        file.write(f"022 {tournament.city}\r\n")
        file.write(f"032 {tournament.federation}\r\n")
        file.write(f"042 {tournament.start_date.strftime('%Y/%m/%d')}\r\n")
        file.write(f"052 {tournament.end_date.strftime('%Y/%m/%d')}\r\n")
        file.write(f"062 {tournament.number_players}\r\n")
        file.write(f"072 {tournament.number_rated_players}\r\n")
        file.write(f"082 {tournament.number_teams}\r\n")
        file.write(f"092 {tournament.type_tournament}\r\n")
        file.write(f"102 {tournament.chief_arbiter}\r\n")
        if (
            tournament.deputy_arbiters is not None
            and len(tournament.deputy_arbiters) > 0
        ):
            for idx, deputy_arbiter in enumerate(tournament.deputy_arbiters):
                file.write(f"112 {deputy_arbiter}\r\n")
        # 112 deputy arbiters, still to implement
        file.write(f"122 {tournament.tempo}\r\n")
        write_round_dates(file, tournament.round_dates)
        write_players(file, tournament.players)


def write_round_dates(file, round_dates: list):
    """Write round dates to the file.

    Args:
        file: The file object to write to.
        round_dates (list): List of date objects representing round dates.
    """
    file.write(
        "132                                                                                      "
    )
    for round_date in round_dates:
        file.write(f"  {round_date.strftime('%y/%m/%d')}")
    file.write("  \r\n")


def write_players(file, players: dict):
    """Write all players to the file.

    Args:
        file: The file object to write to.
        players (dict): Dictionary of Player objects keyed by starting rank.
    """
    for _, player in players.items():
        if not player.removed:
            write_player(file, player, players)


def write_player(file, player: Player, players: dict):
    """Write a single player to the file.

    Args:
        file: The file object to write to.
        player (Player): The Player object to write.
        players (dict): Dictionary of all players (needed for round information).
    """
    file.write("001 ")
    file.write(f"{player.new_starting_rank:>4} ")
    file.write(f"{player.sex}")
    file.write(f"{player.title:>3} ")
    file.write(f"{player.name:<32} ")
    file.write(f"{player.rating:>4} ")
    file.write(f"{player.federation:<3} ")
    file.write(f"{player.fide_number:>11} ")
    file.write(f"{player.birth_date.strftime('%Y/%m/%d')} ")
    file.write(f"{player.points:>4.1f} ")
    file.write(f"{player.new_rank:>4}  ")
    write_player_rounds(file, player.rounds, players)
    file.write("\r\n")


def write_player_rounds(file, player_rounds: list, players: dict):
    """Write all rounds for a player to the file.

    Args:
        file: The file object to write to.
        player_rounds (list): List of Round objects for the player.
        players (dict): Dictionary of all players (needed to look up new starting ranks).
    """
    for player_round in player_rounds:
        write_player_round(file, player_round, players)


def write_player_round(file, player_round: Round, players: dict):
    """Write a single round for a player to the file.

    Args:
        file: The file object to write to.
        player_round (Round): The Round object to write.
        players (dict): Dictionary of all players (needed to look up new starting ranks).
    """
    if player_round.opponent_starting_rank == 0:
        file.write("0000 ")
    else:
        file.write(
            f"{players[player_round.opponent_starting_rank].new_starting_rank:>4} "
        )
    file.write(f"{player_round.color} ")
    file.write(f"{player_round.result}  ")
