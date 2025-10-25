"""
Parser functions for FIDE tournament files.
"""

from datetime import date
from logzero import logger

from .models import Tournament, Player, Round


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
    """Parse a round date string in YY/MM/DD format.

    Args:
        string (str): The date string to parse.

    Returns:
        date: The parsed date object.
    """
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
    """Parse all rounds for a player from the rounds string.

    Args:
        string (str): The string containing all round information for a player.

    Returns:
        list[Round]: List of Round objects.
    """
    logger.debug(f"{string=}")
    pointer = 0
    length_string = len(string.rstrip())
    round_number = 1
    rounds = []
    while pointer + 1 <= length_string:
        round_string = string[pointer : pointer + 8]
        logger.debug(f"{round_string=}")
        round_obj = parse_player_round(round_string, round_number)
        rounds.append(round_obj)

        pointer = pointer + 10
        round_number = round_number + 1

    return rounds


def parse_player_round(string: str, round_number: int) -> Round:
    """Parse a single round for a player.

    Args:
        string (str): The string containing round information.
        round_number (int): The round number.

    Returns:
        Round: A Round object with the parsed information.
    """
    logger.debug(f"{string=}")
    opponent_starting_rank = int(string[0:4])
    color = string[5]
    result = string[7]
    player_round = Round(opponent_starting_rank, color, result)
    return player_round


def parse_team(line: str, tournament: Tournament):
    """Parse team information (currently not supported).

    Args:
        line (str): The line containing team information.
        tournament (Tournament): The Tournament object.
    """
    # team tournaments are currently not supported
    return
