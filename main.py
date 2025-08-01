#!/usr/bin/env python3
"""
The module fide-cleaner takes a FIDE rating file and removes references to players designated by the user.
"""

__author__ = "Damien André"
__version__ = "0.1.0"
__license__ = "MIT"

import argparse
from logzero import logger, loglevel
import logging
from dataclasses import dataclass
from datetime import date

loglevel(logging.DEBUG)


@dataclass
class Tournament:
    """A class representing a chess tournament.

    This class stores and manages information about a chess tournament, including
    tournament details, participants, and schedule.

    Attributes:
        tournament_name (str): The name of the tournament.
        city (str): The city where the tournament takes place.
        federation (str): The organizing chess federation.
        start_date (date): The start date of the tournament.
        end_date (date): The end date of the tournament.
        number_players (int): Total number of players participating.
        number_rated_players (int): Number of rated players participating.
        type_tournament (str): The type/format of the tournament.
        chief_arbiter (str): Name of the chief arbiter.
        deputy_arbiters (list[str]): List of deputy arbiters' names.
        tempo (str): Time control format for the games.
        round_dates (list[date]): List of dates for each round.
        players (dict): Dictionary containing player information.
        number_teams (int): Number of teams participating (if applicable).
    """

    tournament_name: str = ""
    city: str = ""
    federation: str = ""
    start_date: date = date(2000, 1, 1)
    end_date: date = date(2000, 1, 1)
    number_players: int = 0
    number_rated_players: int = 0
    type_tournament: str = ""
    chief_arbiter: str = ""
    deputy_arbiters: list[str] = None
    tempo: str = ""
    round_dates: list[date] = None
    players: dict = None
    number_teams: int = 0


@dataclass
class Round:
    """
    A class representing a chess round.

    Attributes:
        opponent_starting_rank (int): The initial ranking of the opponent at the start of the tournament.
        color (str): The color of the pieces played ('W' for white, 'B' for black).
        result (str): The outcome of the round ('1' for win, '0' for loss, '0.5' for draw).
    """

    opponent_starting_rank: int
    color: str
    result: str


@dataclass
class Player:
    """A class representing a chess player in a tournament.

    This class holds all relevant information about a player including their personal details,
    tournament performance, and FIDE (International Chess Federation) information.

    Attributes:
        starting_rank (int): Initial ranking of the player at the start of the tournament
        sex (str): Player's gender
        title (str): Player's chess title (GM, IM, FM, etc.)
        name (str): Player's full name
        rating (str): Player's chess rating
        federation (str): Player's chess federation or country
        fide_number (str): Player's FIDE identification number
        birth_date (date): Player's date of birth
        points (float): Current points scored in the tournament
        rank (int): Current rank in the tournament
        rounds (list[Round]): List of rounds played by the player
        new_starting_rank (int): Updated starting rank
        new_rank (int): Updated rank after tournament
        removed (bool): Flag indicating if player has been removed from tournament (default: False)
    """

    starting_rank: int
    sex: str
    title: str
    name: str
    rating: str
    federation: str
    fide_number: str
    birth_date: date
    points: float
    rank: int
    rounds: list[Round]
    new_starting_rank: int
    new_rank: int
    removed: bool = False


def read_file(filename: str) -> list[str]:
    """Reads a file and returns its contents as a list of strings.

    Args:
        filename (str): The path to the file to be read.

    Returns:
        list[str]: A list where each element is a line from the file, including newline characters.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        IOError: If there are issues reading the file.

    Note:
        The file is read using 'latin-1' encoding.
    """
    with open(filename, encoding="latin-1", mode="r") as file:
        lines = [line for line in file]
    return lines


def parse_line(line: str, tournament: Tournament):
    """Parse a given line of the file and fills in the needed information in the Tournament object.

    This function examines the first 3 characters of each line to determine its type and delegates
    the parsing to specialized functions based on the line identifier.

    Line identifiers and their meanings:
        012: Tournament name
        022: City
        032: Federation
        042: Start date
        052: End date
        062: Number of players
        072: Number of rated players
        082: Number of teams
        092: Tournament type
        102: Chief arbiter
        112: Deputy arbiter
        122: Tempo
        132: Rounds
        001: Player information
        013: Team information

    Args:
        line (str): The line to parse from the file
        tournament (Tournament): Tournament object to be populated with the parsed information

    Returns:
        None: The function modifies the tournament object in place
    """
    line_identifier = line[0:3]
    logger.debug(line_identifier)

    match line_identifier:
        case "012":
            parse_tournament_name(line[4:], tournament)
        case "022":
            parse_city(line[4:], tournament)
        case "032":
            parse_federation(line[4:], tournament)
        case "042":
            parse_start_date(line[4:], tournament)
        case "052":
            parse_end_date(line[4:], tournament)
        case "062":
            parse_number_players(line[4:], tournament)
        case "072":
            parse_number_rated_players(line[4:], tournament)
        case "082":
            parse_number_teams(line[4:], tournament)
        case "092":
            parse_tournament_type(line[4:], tournament)
        case "102":
            parse_chief_arbiter(line[4:], tournament)
        case "112":
            parse_deputy_arbiter(line[4:], tournament)
        case "122":
            parse_tempo(line[4:], tournament)
        case "132":
            parse_rounds(line[4:], tournament)
        case "001":
            parse_player(line[4:], tournament)
        case "013":
            parse_team(line[4:], tournament)


def parse_tournament_name(line: str, tournament: Tournament):
    """Parses the tournament name from a line and updates the Tournament object.

    Args:
        line (str): The line containing the tournament name.
        tournament (Tournament): The Tournament object to update.
    """
    tournament_name = line.rstrip()
    logger.debug(f"{tournament_name=}")
    tournament.tournament_name = tournament_name


def parse_city(line: str, tournament: Tournament):
    """Parses the city from a line and updates the Tournament object.

    Args:
        line (str): The line containing the city name.
        tournament (Tournament): The Tournament object to update.
    """
    city = line.rstrip()
    logger.debug(f"{city=}")
    tournament.city = city


def parse_federation(line: str, tournament: Tournament):
    """Parses the federation from a line and updates the Tournament object.

    Args:
        line (str): The line containing the federation name.
        tournament (Tournament): The Tournament object to update.
    """
    federation = line.rstrip()
    logger.debug(f"{federation=}")
    tournament.federation = federation


def parse_start_date(line: str, tournament: Tournament):
    """Parses the start date from a line and updates the Tournament object.

    Args:
        line (str): The line containing the start date.
        tournament (Tournament): The Tournament object to update.
    """
    date_str = line.rstrip()
    logger.debug(f"{date_str=}")
    start_date = parse_date(date_str)
    tournament.start_date = start_date


def parse_end_date(line: str, tournament: Tournament):
    """Parses the end date from a line and updates the Tournament object.

    Args:
        line (str): The line containing the end date.
        tournament (Tournament): The Tournament object to update.
    """
    date_str = line.rstrip()
    logger.debug(f"{date_str=}")
    end_date = parse_date(date_str)
    tournament.end_date = end_date


def parse_date(string: str) -> date:
    """Parses a date string in 'YYYY/MM/DD' format and returns a date object.

    Args:
        string (str): The date string to parse.

    Returns:
        date: The parsed date object.
    """
    logger.debug(f"{string=}")
    year = int(string[0:4])
    month = int(string[5:7])
    day = int(string[8:10])
    logger.debug(f"{year=}")
    logger.debug(f"{month=}")
    logger.debug(f"{day=}")
    return date(year, month, day)


def parse_number_players(line: str, tournament: Tournament):
    """Parses the number of players from a line and updates the Tournament object.

    Args:
        line (str): The line containing the number of players.
        tournament (Tournament): The Tournament object to update.
    """
    number_players = int(line.rstrip())
    logger.debug(f"{number_players=}")
    tournament.number_players = number_players


def parse_number_rated_players(line: str, tournament: Tournament):
    """Parses the number of rated players from a line and updates the Tournament object.

    Args:
        line (str): The line containing the number of rated players.
        tournament (Tournament): The Tournament object to update.
    """
    number_rated_players = int(line.rstrip())
    logger.debug(f"{number_rated_players=}")
    tournament.number_rated_players = number_rated_players


def parse_number_teams(line: str, tournament: Tournament):
    """Parses the number of teams from a line and updates the Tournament object.

    Args:
        line (str): The line containing the number of teams.
        tournament (Tournament): The Tournament object to update.
    """
    number_teams = int(line.rstrip())
    logger.debug(f"{number_teams=}")
    tournament.number_teams = number_teams


def parse_tournament_type(line: str, tournament: Tournament):
    """Parses the tournament type from a line and updates the Tournament object.

    Args:
        line (str): The line containing the tournament type.
        tournament (Tournament): The Tournament object to update.
    """
    tournament_type = line.rstrip()
    logger.debug(f"{tournament_type=}")
    tournament.type_tournament = tournament_type


def parse_chief_arbiter(line: str, tournament: Tournament):
    """Parses the chief arbiter's name from a line and updates the Tournament object.

    Args:
        line (str): The line containing the chief arbiter's name.
        tournament (Tournament): The Tournament object to update.
    """
    chief_arbiter = line.rstrip()
    logger.debug(f"{chief_arbiter=}")
    tournament.chief_arbiter = chief_arbiter


def parse_deputy_arbiter(line: str, tournament: Tournament):
    """Parses a deputy arbiter's name from a line and adds it to the Tournament object.

    Args:
        line (str): The line containing the deputy arbiter's name.
        tournament (Tournament): The Tournament object to update.
    """
    deputy_arbiter = line.rstrip()
    logger.debug(f"{deputy_arbiter=}")
    if tournament.deputy_arbiters is None:
        # initialize list
        tournament.deputy_arbiters = []
    tournament.deputy_arbiters.append(deputy_arbiter)


def parse_tempo(line: str, tournament: Tournament):
    """Parses the tempo (time control) from a line and updates the Tournament object.

    Args:
        line (str): The line containing the tempo.
        tournament (Tournament): The Tournament object to update.
    """
    tempo = line.rstrip()
    logger.debug(f"{tempo=}")
    tournament.tempo = tempo


def parse_rounds(line: str, tournament: Tournament):
    """
    Parses the dates of the rounds from a given line and updates the tournament's round dates.

    The function expects the line to have specific positions for round dates:
    - Position 92 - 99: Round 1 date (YY/MM/DD)
    - Position 102 - 109: Round 2 date (YY/MM/DD)
    - Position 112 - 119: Round 3 date (YY/MM/DD)

    Note: The first 4 characters of the line are assumed to be already removed.

    Args:
        line (str): The line containing the round dates.
        tournament (Tournament): The tournament object to update with the parsed round dates.

    Returns:
        None
    """
    pointer = 87
    length_string = len(line.rstrip())
    while pointer + 1 <= length_string:
        date_round = parse_round_date(line[pointer : pointer + 8])
        logger.debug(f"{date_round=}")
        if tournament.round_dates is None:
            # initialize list
            tournament.round_dates = []
        tournament.round_dates.append(date_round)

        pointer = pointer + 10


def parse_round_date(string: str) -> date:
    # Format of the date: YY/MM/DD
    logger.debug(f"{string=}")
    year = int(string[0:2]) + 2000
    month = int(string[3:5])
    day = int(string[6:])
    logger.debug(f"{year=}")
    logger.debug(f"{month=}")
    logger.debug(f"{day=}")
    return date(year, month, day)


def parse_player(line: str, tournament: Tournament):
    """Parse a player line from a FIDE tournament file and create a Player object.

    The function parses a line containing player information according to the FIDE tournament file format
    and creates a Player object with the extracted data. The player is then added to the tournament's
    player dictionary.

    Args:
        line (str): A string containing player information in FIDE tournament format
        tournament (Tournament): The tournament object to add the player to

    Returns:
        None: The function updates the tournament object directly

    Example:
        Line format:
        '   1 m FM Marechal, Andy                    2286 BEL      202355 1978/01/17 10.5    1'

    Fields:
        - Starting rank (pos 1-3)
        - Sex (pos 5)
        - Title (pos 11-13)
        - Name (pos 15-47)
        - FIDE Rating (pos 49-52)
        - Federation (pos 54-56)
        - FIDE Number (pos 58-68)
        - Birth Date (pos 70-79)
        - Points (pos 81-84)
        - Rank (pos 86-89)
        - Rounds information (pos 92+)
    """
    logger.debug(f"{line=}")
    logger.debug(f"{line[0:4]=} {line[5]=}")
    starting_rank = int(line[0:4])
    sex = line[5]
    title = line[6:9]
    name = line[10:43]
    fide_rating = int(line[44:48])
    federation = line[49:52]
    fide_number = int(line[53:64])
    birth_date = parse_date(line[65:75])
    points = float(line[76:80])
    rank = int(line[81:85])

    logger.debug(
        f"{starting_rank=} {sex=} {title=} {name=} {fide_rating=} {federation=} {fide_number=} {birth_date=} {points=} {rank=}"
    )

    player = Player(
        starting_rank,
        sex,
        title,
        name,
        fide_rating,
        federation,
        fide_number,
        birth_date,
        points,
        rank,
        [],
        starting_rank,
        rank,
    )

    if tournament.players is None:
        tournament.players = dict()
    tournament.players[starting_rank] = player

    rounds = parse_player_rounds(line[87:])
    tournament.players[starting_rank].rounds = rounds


def parse_player_rounds(string: str) -> list[Round]:
    # string='0000 - U     9 b 0    19 w 1    16 w 1     2 b 0    25 b 1    33 w 1    14 b 0     7 w 0    13 w =    23 b 1  \n'
    logger.debug(f"{string=}")
    pointer = 0
    length_string = len(string.rstrip())
    round_number = 1
    rounds = []
    while pointer + 1 <= length_string:
        round_string = string[pointer : pointer + 8]
        logger.debug(f"{round_string=}")
        round = parse_player_round(round_string, round_number)
        rounds.append(round)

        pointer = pointer + 10
        round_number = round_number + 1

    return rounds


def parse_player_round(string: str, round_number: int) -> Round:
    logger.debug(f"{string=}")
    opponent_starting_rank = int(string[0:4])
    color = string[5]
    result = string[7]
    player_round = Round(opponent_starting_rank, color, result)
    return player_round


def parse_team(line: str, tournament: Tournament):
    # team tournaments are currently not supported
    return


def remove_player(player_to_remove_rank: int, tournament: Tournament):
    player_to_remove = tournament.players[player_to_remove_rank]
    player_to_remove.removed = True
    player_to_remove.new_rank = 0
    player_to_remove.new_starting_rank = 0

    reassign_ranks(player_to_remove.rank, tournament)
    reassign_starting_ranks(player_to_remove.starting_rank, tournament)
    delete_removed_player_pairings(player_to_remove.starting_rank, tournament)
    adapt_number_players(player_to_remove.rating, tournament)


def reassign_ranks(player_to_remove_rank: int, tournament: Tournament):
    for _, player in tournament.players.items():
        if player.rank > player_to_remove_rank:
            player.new_rank = player.new_rank - 1


def reassign_starting_ranks(
    player_to_remove_starting_rank: int, tournament: Tournament
):
    for _, player in tournament.players.items():
        if player.starting_rank > player_to_remove_starting_rank:
            player.new_starting_rank = player.new_starting_rank - 1


def delete_removed_player_pairings(
    player_to_remove_starting_rank: int, tournament: Tournament
):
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
    tournament.number_players -= 1
    if player_to_remove_fide_rating > 0:
        tournament.number_rated_players -= 1


def write_cleaned_file(filename: str, tournament: Tournament):
    """Writes the cleaned file on basis of the tournament object"""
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
        # 112 deputy arbiters, still to implement
        file.write(f"122 {tournament.tempo}\r\n")
        write_round_dates(file, tournament.round_dates)
        write_players(file, tournament.players)


def write_round_dates(file, round_dates: list):
    file.write(
        "132                                                                                      "
    )
    for round_date in round_dates:
        file.write(f"  {round_date.strftime('%y/%m/%d')}")
    file.write("  \r\n")


def write_players(file, players: dict):
    for _, player in players.items():
        if not player.removed:
            write_player(file, player, players)


def write_player(file, player: Player, players: dict):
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
    for player_round in player_rounds:
        write_player_round(file, player_round, players)


def write_player_round(file, player_round: Round, players: dict):
    if player_round.opponent_starting_rank == 0:
        file.write("0000 ")
    else:
        file.write(
            f"{players[player_round.opponent_starting_rank].new_starting_rank:>4} "
        )
    file.write(f"{player_round.color} ")
    file.write(f"{player_round.result}  ")


def set_logger_level(level: int):
    match level:
        case 0:
            loglevel(logging.ERROR)
        case 1:
            loglevel(logging.WARNING)
        case 2:
            loglevel(logging.INFO)
        case _:
            loglevel(logging.DEBUG)


def main(args):
    """Main entry point of the app.

    This function processes a file containing tournament data, optionally removes specified players,
    and writes the cleaned data to a new file.

    Args:
        args: Argument namespace containing:
            - verbose: Logging verbosity level
            - filename: Path to input file to process
            - remove: Comma-separated string of player ranks to remove (optional)

    Returns:
        None

    The function:
    1. Sets up logging based on verbosity
    2. Reads and parses the input file into a Tournament object
    3. Removes specified players if any
    4. Writes cleaned tournament data to a new file with "_CLEANED" suffix
    """
    set_logger_level(args.verbose)

    logger.log
    logger.debug(args)
    lines = read_file(args.filename)

    tournament = Tournament()

    for line in lines:
        parse_line(line, tournament)
    logger.debug(tournament)

    if args.remove is None:
        players_to_remove = []
    else:
        players_to_remove = args.remove.split(",")
    logger.debug(f"{players_to_remove=}")

    for player_str in players_to_remove:
        player_rank = int(player_str)
        remove_player(player_rank, tournament)
    logger.debug(tournament)

    output_filename = f"{args.filename}_CLEANED.txt"
    logger.info(f"{output_filename=}")
    write_cleaned_file(output_filename, tournament)


if __name__ == "__main__":
    """ This is executed when run from the command line """
    parser = argparse.ArgumentParser()

    # Required positional argument
    parser.add_argument(
        "filename", help="Name of the fide rating file that must be cleaned up"
    )

    # Optional argument which requires a parameter (eg. -d test)
    parser.add_argument(
        "-r",
        "--remove",
        action="store",
        help="number of the player(s) to remove. If several players, indicate them separated with a comma (without space)",
    )

    # Optional verbosity counter (eg. -v, -vv, -vvv, etc.)
    parser.add_argument(
        "-v", "--verbose", action="count", default=0, help="Verbosity (-v, -vv, etc)"
    )

    # Specify output of "--version"
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s (version {version})".format(version=__version__),
    )

    args = parser.parse_args()
    main(args)
