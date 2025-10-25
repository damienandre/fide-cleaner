"""
Data models for FIDE tournament data.
"""

from dataclasses import dataclass
from datetime import date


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
    deputy_arbiters: list[str] | None = None
    tempo: str = ""
    round_dates: list[date] | None = None
    players: dict | None = None
    number_teams: int = 0
