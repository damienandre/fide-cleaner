"""
FIDE Cleaner - A tool to clean FIDE tournament rating files.

This package provides functionality to parse FIDE tournament files,
remove specified players, and generate cleaned output files.
"""

__version__ = "0.1.0"
__author__ = "Damien André"
__license__ = "MIT"

from .models import Tournament, Player, Round
from .parser import read_file, parse_line
from .core import remove_player
from .writer import write_cleaned_file

__all__ = [
    "Tournament",
    "Player",
    "Round",
    "read_file",
    "parse_line",
    "remove_player",
    "write_cleaned_file",
]
