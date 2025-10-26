# FIDE Cleaner

A Python tool to clean FIDE (International Chess Federation) tournament rating files by removing specified players and adjusting rankings accordingly.

## Overview

FIDE Cleaner processes tournament files in the FIDE data exchange format, allowing chess arbiters to remove players from tournament reports while maintaining correct rankings, pairings, and statistics. This is useful when players need to be withdrawn from official FIDE rating submissions.

## Features

- Parse FIDE tournament exchange format files
- Remove one or multiple players from tournament records
- Automatically recalculate player rankings and starting ranks
- Update opponent pairings and remove games against withdrawn players
- Adjust player points after removing pairings
- Update tournament statistics (number of players, rated players)
- Generate cleaned tournament files ready for FIDE submission

## Installation

### From PyPI (once published)

```bash
pip install fide-cleaner
```

### From Source

```bash
git clone https://github.com/damienandre/fide-cleaner.git
cd fide-cleaner
pip install -e .
```

## Usage

### Command Line

After installation, you can use the `fide-cleaner` command:

Basic usage:

```bash
fide-cleaner tournament_file.txt
```

Remove a single player (by starting rank):

```bash
fide-cleaner tournament_file.txt -r 5
```

Remove multiple players:

```bash
fide-cleaner tournament_file.txt -r 5,12,18
```

Increase verbosity for debugging:

```bash
fide-cleaner tournament_file.txt -v      # WARNING level
fide-cleaner tournament_file.txt -vv     # INFO level
fide-cleaner tournament_file.txt -vvv    # DEBUG level
```

Show version:

```bash
fide-cleaner --version
```

**Note:** If you installed using `uv`, prefix commands with `uv run`:

```bash
uv run fide-cleaner tournament_file.txt -r 5
```

Alternatively, you can run it as a Python module:

```bash
python -m fide_cleaner tournament_file.txt -r 5
```

### Output

The tool generates a cleaned file with the suffix `_CLEANED.txt`:

```
Input:  tournament_file.txt
Output: tournament_file.txt_CLEANED.txt
```

## FIDE Exchange Format

This tool works with the FIDE data exchange format for tournament results. The format includes:

- Tournament metadata (name, location, dates, arbiters)
- Player information (name, rating, federation, FIDE number)
- Round-by-round results and pairings

For format specification, see `docs/fidexchg.txt`.

## Example

```bash
# Remove players ranked 3 and 7 from the tournament
fide-cleaner data/tournament.txt -r 3,7

# With uv
uv run fide-cleaner data/tournament.txt -r 3,7

# Output: data/tournament.txt_CLEANED.txt
```

The cleaned file will have:
- Players 3 and 7 removed
- All remaining players' ranks adjusted
- Pairings against removed players converted to byes
- Points recalculated where necessary
- Tournament player counts updated

## Development

### Setup Development Environment

#### Using uv (recommended)

```bash
# Clone the repository
git clone https://github.com/damienandre/fide-cleaner.git
cd fide-cleaner

# Sync environment and install dependencies
uv sync

# Run commands with uv run
uv run fide-cleaner data/tournament.txt -r 5
```

#### Using pip

```bash
# Clone the repository
git clone https://github.com/damienandre/fide-cleaner.git
cd fide-cleaner

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install with development dependencies
pip install -e ".[dev]"

# Run commands directly (venv must be activated)
fide-cleaner data/tournament.txt -r 5
```

### Running Tests

```bash
# With uv
uv run pytest
uv run pytest --cov=fide_cleaner

# With pip (venv activated)
pytest
pytest --cov=fide_cleaner
```

### Code Quality

```bash
# With uv
uv run ruff check .
uv run ruff format .

# With pip (venv activated)
ruff check .
ruff format .
```

## Requirements

- Python 3.13 or higher
- logzero >= 1.7.0

## File Structure

```
fide-cleaner/
├── src/
│   └── fide_cleaner/        # Main package
│       ├── __init__.py      # Package initialization
│       ├── __main__.py      # Module entry point
│       ├── cli.py           # Command-line interface
│       ├── core.py          # Business logic
│       ├── models.py        # Data models
│       ├── parser.py        # FIDE file parsing
│       └── writer.py        # FIDE file writing
├── tests/                   # Test suite
│   ├── test_core.py
│   ├── test_models.py
│   └── test_parser.py
├── docs/
│   └── fidexchg.txt         # FIDE exchange format specification
├── data/                    # Tournament data files (gitignored)
├── pyproject.toml           # Project configuration
├── README.md                # This file
└── LICENSE                  # MIT License
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Damien André

## Acknowledgments

- FIDE exchange format specification by Christian Krause (GER)
- Built for chess arbiters and tournament organizers

## Support

If you encounter any issues or have questions:
- Open an issue on [GitHub](https://github.com/damienandre/fide-cleaner/issues)
- Check the FIDE format specification in `docs/fidexchg.txt`

## Version History

- **0.1.0** (2025) - Initial release
  - Basic player removal functionality
  - Automatic rank recalculation
  - Pairing adjustments
  - Tournament statistics updates
