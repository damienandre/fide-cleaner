# Package Structure

Your FIDE Cleaner project has been restructured into a proper Python package. Here's the new organization:

## Directory Layout

```
fide-cleaner/
├── src/
│   └── fide_cleaner/              # Main package
│       ├── __init__.py            # Package initialization and exports
│       ├── __main__.py            # Module entry point (python -m fide_cleaner)
│       ├── cli.py                 # Command-line interface logic
│       ├── core.py                # Player removal and business logic
│       ├── models.py              # Data models (Tournament, Player, Round)
│       ├── parser.py              # FIDE file parsing functions
│       └── writer.py              # FIDE file writing functions
│
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── test_core.py               # Tests for core logic
│   ├── test_models.py             # Tests for data models
│   └── test_parser.py             # Tests for parser functions
│
├── docs/                          # Documentation
│   └── fidexchg.txt               # FIDE exchange format specification
│
├── data/                          # Tournament data files (gitignored)
│   └── .gitkeep                   # Keeps directory in git
│
├── pyproject.toml                 # Project configuration and dependencies
├── README.md                      # Project documentation
├── LICENSE                        # MIT License
├── main.py                        # Legacy script (can be removed)
└── tests.py                       # Old demo tests (can be removed)
```

## Module Breakdown

### src/fide_cleaner/models.py
- `Tournament`: Dataclass for tournament metadata
- `Player`: Dataclass for player information
- `Round`: Dataclass for round/pairing information

### src/fide_cleaner/parser.py
- `read_file()`: Read FIDE format files
- `parse_line()`: Parse individual lines
- `parse_player()`, `parse_tournament_name()`, etc.: Specific parsers
- Date parsing utilities

### src/fide_cleaner/writer.py
- `write_cleaned_file()`: Write cleaned tournament data
- `write_player()`, `write_round_dates()`, etc.: Specific writers

### src/fide_cleaner/core.py
- `remove_player()`: Main removal logic
- `reassign_ranks()`: Update player rankings
- `reassign_starting_ranks()`: Update starting positions
- `delete_removed_player_pairings()`: Clean up pairings
- `adapt_number_players()`: Update statistics

### src/fide_cleaner/cli.py
- `main()`: Main entry point
- `create_parser()`: Argument parser configuration
- `set_logger_level()`: Logging configuration

## Usage After Restructuring

### Install the package
```bash
pip install -e .
```

### Run as installed command
```bash
fide-cleaner data/tournament.txt -r 5
```

### Run as Python module
```bash
python -m fide_cleaner data/tournament.txt -r 5
```

### Run tests
```bash
pytest
pytest --cov=fide_cleaner
```

### Import in Python code
```python
from fide_cleaner import Tournament, Player, read_file, remove_player

# Use the package programmatically
tournament = Tournament()
lines = read_file("data/tournament.txt")
# ... etc
```

## Benefits of This Structure

1. **Modularity**: Code is organized into logical modules
2. **Testability**: Each module can be tested independently
3. **Maintainability**: Easier to find and modify specific functionality
4. **Reusability**: Functions can be imported and used programmatically
5. **Standards Compliance**: Follows Python packaging best practices
6. **PyPI Ready**: Can be published to PyPI
7. **Installation**: Can be installed via pip

## Next Steps

1. Remove old files:
   - `main.py` (replaced by src/fide_cleaner/)
   - `tests.py` (replaced by tests/ directory)

2. Test the package:
   ```bash
   pip install -e ".[dev]"
   pytest
   ```

3. Build and publish:
   ```bash
   pip install build twine
   python -m build
   twine upload dist/*
   ```
