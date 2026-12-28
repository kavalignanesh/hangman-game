
import json
import random
from pathlib import Path


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "words.json"
)


def load_words():
    """Load the word database from the JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError) as error:
        raise RuntimeError(
            f"Could not load the word database: {error}"
        ) from error


def get_categories():
    """Return all available word categories."""
    return list(load_words().keys())


def get_random_word(difficulty, category="random"):
    """Select a random word using difficulty and category."""
    difficulty = difficulty.lower()
    category = category.lower()

    words = load_words()

    if difficulty not in ("easy", "medium", "hard"):
        raise ValueError("Invalid difficulty level.")

    if category == "random":
        eligible = [name for name, levels in words.items() if levels.get(difficulty)]
        if not eligible:
            raise ValueError("No words available for this difficulty.")
        category = random.choice(eligible)

    if category not in words:
        raise ValueError("Invalid word category.")

    word_pool = words[category].get(difficulty, [])

    if not word_pool:
        raise ValueError("No words available for this selection.")

    return random.choice(word_pool).lower()


if __name__ == "__main__":
    print("Available categories:", get_categories())

    for difficulty in ("easy", "medium", "hard"):
        word = get_random_word(difficulty, "random")
        print(f"{difficulty.title()}: {word}")
