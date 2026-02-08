# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

FIDE Cleaner is a Python CLI tool for chess arbiters to clean FIDE tournament rating files by removing specified players and automatically recalculating rankings, pairings, and statistics.

## Commands

### Development with uv (recommended)
```bash
uv sync                                    # Install dependencies
uv run fide-cleaner data/tournament.txt -r 5   # Run CLI
uv run pytest                              # Run all tests
uv run pytest tests/test_core.py::TestRemovePlayer::test_reassign_ranks  # Run single test
uv run pytest --cov=fide_cleaner           # Run tests with coverage
uv run ruff check .                        # Lint
uv run ruff format .                       # Format
```

### Development with pip
```bash
pip install -e ".[dev]"                    # Install with dev dependencies
pytest                                     # Run tests
ruff check . && ruff format .              # Lint and format
```

## Architecture

The package follows a clean separation of concerns in `src/fide_cleaner/`:

- **models.py** - Data structures: `Tournament`, `Player`, `Round` dataclasses
- **parser.py** - Reads FIDE format files and populates Tournament object. Line identifiers (012, 022, 001, etc.) route to specific parsers
- **core.py** - Business logic: `remove_player()` orchestrates removal, calls `reassign_ranks()`, `reassign_starting_ranks()`, `delete_removed_player_pairings()`, `adapt_number_players()`
- **writer.py** - Outputs cleaned tournament in FIDE format
- **cli.py** - Entry point `main()`, argument parsing, logging setup

### Data Flow
```
FIDE file → parser.read_file() → parser.parse_line() → Tournament object
Tournament + removal list → core.remove_player() → modified Tournament
Tournament → writer.write_cleaned_file() → FIDE file with _CLEANED.txt suffix
```

### Key Implementation Details
- Files use `latin-1` encoding with `\r\n` line endings (FIDE standard)
- Player tracks both original (`starting_rank`, `rank`) and new (`new_starting_rank`, `new_rank`) values
- Removed players get `removed=True` and are excluded from output
- Opponent pairings against removed players become byes (opponent=0000, color=-, result=Z)
- FIDE format specification: `docs/fidexchg.txt`

## Testing

Tests use unittest framework in `tests/`. Run a specific test class or method:
```bash
uv run pytest tests/test_core.py -v
uv run pytest tests/test_parser.py::TestDateParser::test_parse_date -v
```
