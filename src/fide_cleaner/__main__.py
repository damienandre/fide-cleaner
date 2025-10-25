"""
Entry point for running fide_cleaner as a module.

This allows the package to be run with: python -m fide_cleaner
"""

from .cli import main

if __name__ == "__main__":
    main()
