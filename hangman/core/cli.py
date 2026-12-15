
from hangman.core.game_engine import HangmanGame
from hangman.core.word_selector import get_random_word, get_categories


HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    ========
    """
]


def choose_difficulty():
    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choices = {
        "1": "easy",
        "2": "medium",
        "3": "hard"
    }

    while True:
        choice = input("Enter your choice: ").strip()

        if choice in choices:
            return choices[choice]

        print("Invalid choice. Please select 1, 2, or 3.")


def choose_category():
    categories = get_categories()

    print("\nChoose a category:")
    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category.title()}")

    print(f"{len(categories) + 1}. Random")

    while True:
        choice = input("Enter your choice: ").strip()

        if choice.isdigit():
            number = int(choice)

            if 1 <= number <= len(categories):
                return categories[number - 1]

            if number == len(categories) + 1:
                return "random"

        print("Invalid choice. Please try again.")


def play_round():
    difficulty = choose_difficulty()
    category = choose_category()

    word = get_random_word(difficulty, category)
    game = HangmanGame(word)

    print("\nGame started! Guess the hidden word.")

    while not game.is_over():
        mistakes = game.max_attempts - game.remaining_attempts

        print(HANGMAN_STAGES[mistakes])
        print("\nWord:", game.get_display_word())
        print("Attempts remaining:", game.remaining_attempts)

        guessed = sorted(game.guessed_letters)
        print("Guessed letters:", ", ".join(guessed) if guessed else "None")

        letter = input("\nEnter a letter: ").strip()

        if not letter:
            print("Please enter a letter.")
            continue

        result = game.guess(letter)

        messages = {
            "correct": "Good guess!",
            "incorrect": "Wrong guess!",
            "duplicate": "You already guessed that letter.",
            "invalid": "Enter exactly one alphabetic letter.",
            "finished": "This game has already ended."
        }

        print(messages[result])

    mistakes = game.max_attempts - game.remaining_attempts
    print(HANGMAN_STAGES[mistakes])

    if game.is_won():
        print("\nCongratulations! You guessed the word:", word)
    else:
        print("\nGame over! The word was:", word)


def run_cli():
    print("=" * 40)
    print("           HANGMAN GAME")
    print("=" * 40)

    while True:
        play_round()

        replay = input("\nWould you like to play again? (y/n): ")
        if replay.strip().lower() != "y":
            print("\nThanks for playing Hangman!")
            break


if __name__ == "__main__":
    run_cli()
