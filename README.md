
# Hangman Game

A Python-based Hangman game built from scratch, featuring a modern graphical interface, multiple word categories, difficulty levels, and persistent player statistics.

[![Hangman Game Tests](https://github.com/kavalignanesh/hangman-game/actions/workflows/tests.yml/badge.svg)](https://github.com/kavalignanesh/hangman-game/actions/workflows/tests.yml)

## Screenshots

### Home Screen
![Hangman Home Screen](screenshots/home.png)

### Gameplay
![Hangman Gameplay](screenshots/gameplay.png)

### Winning Screen
![Hangman Winning Screen](screenshots/win.png)

### Player Statistics
![Player Statistics](screenshots/statistics.png)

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
- Windows executable release.

## Technologies Used

- Python
- Tkinter
- JSON
- unittest
- Git and GitHub
- GitHub Actions
- PyInstaller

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
├── screenshots/
│   ├── home.png
│   ├── gameplay.png
│   ├── win.png
│   └── statistics.png
│
├── tests/
│   ├── test_game_engine.py
│   ├── test_stats_manager.py
│   └── test_word_selector.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later.
- Tkinter support. On Windows, install Python with Tcl/Tk enabled. On Debian or Ubuntu, install the system Tkinter package with `sudo apt install python3-tk`.

### Installation

Clone the repository:

```bash
git clone https://github.com/kavalignanesh/hangman-game.git
```

Navigate to the project directory:

```bash
cd hangman-game
```

### Run the Game

From the project folder, use the short launcher for the graphical version:

```bash
python main.py
```

The equivalent module command is:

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

The project includes 33 automated tests covering:

- Game engine
- Statistics manager
- Word selector

GitHub Actions automatically runs the tests when changes are pushed to the main branch or a pull request is created.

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

## Windows Release

A standalone Windows version is available.

**[Download Hangman Game v1.0.0](https://github.com/kavalignanesh/hangman-game/releases/tag/v1.0.0)**

Download `HangmanGame-Windows.zip`, extract the folder, and launch `HangmanGame.exe`.

## Future Improvements

- Sound effects and background music.
- Additional word categories.
- Custom word lists.
- Difficulty-based scoring.
- Additional gameplay enhancements.

## License

This project is available for personal and educational use.
