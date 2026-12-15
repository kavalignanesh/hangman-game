
# Hangman Game

A Python-based Hangman game built from scratch, featuring a graphical user interface, word categories, difficulty levels, and player statistics.

## Features

- Interactive graphical interface built with Tkinter.
- Command-line gameplay.
- Three difficulty levels: Easy, Medium, and Hard.
- Multiple word categories.
- Random word selection.
- On-screen keyboard and keyboard input.
- Visual Hangman drawing.
- Win and loss detection.
- Player statistics tracking.
- Persistent statistics stored using JSON.
- Automated unit tests.

## Technologies Used

- Python
- Tkinter
- JSON
- unittest

## Project Structure

```text
hangman-game/
│
├── main.py
├── hangman/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── cli.py
│   │   ├── game_engine.py
│   │   ├── stats_manager.py
│   │   └── word_selector.py
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   └── words.json
│   │
│   └── gui/
│       └── app.py
│
├── tests/
│   ├── test_game_engine.py
│   ├── test_stats_manager.py
│   └── test_word_selector.py
│
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later.
- Tkinter support.

### Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
```

Navigate to the project directory:

```bash
cd hangman-game
```

### Run the Game

To launch the graphical version:

```bash
python -m hangman.gui.app
```

To launch the command-line version:

```bash
python -m hangman.core.cli
```

## Running Tests

Run the complete automated test suite:

```bash
python -m unittest discover -s tests -v
```

The project currently includes 33 automated tests covering:

- Game engine
- Statistics manager
- Word selector

## Player Statistics

The game tracks:

- Games played
- Wins and losses
- Win percentage
- Current winning streak
- Best winning streak
- Total score
- High score

Statistics are stored locally in JSON format.

## Future Improvements

- Sound effects and background music.
- Additional word categories.
- Custom word lists.
- Difficulty-based scoring.
- Standalone executable packaging.

## License

This project is available for personal and educational use.
