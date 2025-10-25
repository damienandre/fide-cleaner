"""
Command-line interface for FIDE Cleaner.
"""

import argparse
import logging

from logzero import logger, loglevel

from .models import Tournament
from .parser import read_file, parse_line
from .core import remove_player
from .writer import write_cleaned_file


__version__ = "0.1.0"


def set_logger_level(level: int):
    """Set the logging level based on verbosity count.

    Args:
        level (int): Verbosity level (0=ERROR, 1=WARNING, 2=INFO, 3+=DEBUG).
    """
    match level:
        case 0:
            loglevel(logging.ERROR)
        case 1:
            loglevel(logging.WARNING)
        case 2:
            loglevel(logging.INFO)
        case _:
            loglevel(logging.DEBUG)


def main(args=None):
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
    parser = create_parser()
    parsed_args = parser.parse_args(args)

    set_logger_level(parsed_args.verbose)

    logger.debug(parsed_args)
    lines = read_file(parsed_args.filename)

    tournament = Tournament()

    for line in lines:
        parse_line(line, tournament)
    logger.debug(tournament)

    if parsed_args.remove is None:
        players_to_remove = []
    else:
        players_to_remove = parsed_args.remove.split(",")
    logger.debug(f"{players_to_remove=}")

    for player_str in players_to_remove:
        player_rank = int(player_str)
        remove_player(player_rank, tournament)
    logger.debug(tournament)

    output_filename = f"{parsed_args.filename}_CLEANED.txt"
    logger.info(f"{output_filename=}")
    write_cleaned_file(output_filename, tournament)


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser.

    Returns:
        argparse.ArgumentParser: Configured argument parser.
    """
    parser = argparse.ArgumentParser(
        prog="fide-cleaner",
        description="Clean FIDE tournament rating files by removing specified players",
    )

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
        version=f"%(prog)s (version {__version__})",
    )

    return parser


if __name__ == "__main__":
    main()
