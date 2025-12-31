# Project Structure

This document describes the organization of the poker game project.

## Directory Structure

```
project-i53sharm/
├── src/                          # Source code
│   ├── __init__.py
│   ├── main.py                  # Main game entry point (Rich UI)
│   ├── main_wo_files.py        # Testable version without file I/O
│   ├── deck.py                  # Card deck and hand evaluation logic
│   └── Computer_analysis.py    # Computer AI decision-making
│
├── tests/                        # Test files
│   ├── __init__.py
│   ├── test_main.py            # Tests for main game logic
│   ├── test_deck.py            # Tests for deck and hand evaluation
│   └── test_comp_analysis.py   # Tests for computer AI
│
├── docs/                         # Documentation
│   ├── design_report.md        # Original design report
│   ├── how_to_test.md          # Testing instructions
│   ├── test_coverage.md        # Test coverage documentation
│   ├── instructions.md         # Game instructions
│   ├── FIXES_LOG.md            # Log of all logic fixes
│   └── AI_IMPROVEMENTS.md      # Computer AI improvements documentation
│
├── poker_results.txt            # High scores data file
├── README.md                    # Main project README
├── run_game.py                  # Entry point script
└── PROJECT_STRUCTURE.md        # This file
```

## Running the Game

### Option 1: Using the entry point script (Recommended)
```bash
python3 run_game.py
```

### Option 2: Running directly from src
```bash
cd src
python3 main.py
```

### Option 3: Using Python module syntax
```bash
python3 -m src.main
```

## Running Tests

From the project root:
```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_deck.py
pytest tests/test_main.py
pytest tests/test_comp_analysis.py
```

## File Descriptions

### Source Files (`src/`)

- **main.py**: Main game with Rich terminal UI. Handles user interaction, game flow, and display.
- **main_wo_files.py**: Testable version of game logic without file I/O dependencies.
- **deck.py**: All card-related logic including:
  - Deck creation and shuffling
  - Card dealing
  - Hand evaluation (pairs, flushes, straights, etc.)
  - Winner determination
- **Computer_analysis.py**: Advanced computer AI with strategic decision-making based on:
  - Hand strength
  - Pot odds
  - Chip stack management
  - Risk assessment

### Test Files (`tests/`)

- **test_main.py**: Tests for game initialization, betting, rounds, and high scores.
- **test_deck.py**: Comprehensive tests for all hand types and deck operations.
- **test_comp_analysis.py**: Tests for computer AI decision-making.

### Documentation (`docs/`)

- **design_report.md**: Original project design and architecture.
- **how_to_test.md**: Instructions for running tests.
- **test_coverage.md**: Documentation of test coverage.
- **instructions.md**: Game rules and instructions.
- **FIXES_LOG.md**: Detailed log of all logic errors fixed.
- **AI_IMPROVEMENTS.md**: Documentation of computer AI improvements.

## Import Structure

### Within `src/` directory:
Files use relative imports:
```python
import deck
from Computer_analysis import computer_analyzer
```

### From tests:
Tests add `src/` to Python path and import directly:
```python
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import deck
from Computer_analysis import computer_analyzer
```

## Data Files

- **poker_results.txt**: Stores high scores. Located in project root for easy access.

## Notes

- All source code is in `src/` directory for better organization.
- Tests are separate from source code
- Documentation is organized in `docs/` directory
- Entry point script (`run_game.py`) makes it easy to run the game from project root

