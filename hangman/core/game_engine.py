
class HangmanGame:
    def __init__(self, word, max_attempts=6):
        if not isinstance(word, str) or not word.isalpha():
            raise ValueError("word must contain only letters")
        if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
            raise ValueError("max_attempts must be a positive integer")
        self.word = word.lower()
        self.max_attempts = max_attempts
        self.remaining_attempts = max_attempts
        self.guessed_letters = set()

    def guess(self, letter):
        if not isinstance(letter, str):
            return "invalid"
        letter = letter.lower()

        if len(letter) != 1 or not letter.isalpha():
            return "invalid"

        if letter in self.guessed_letters:
            return "duplicate"

        if self.is_over():
            return "finished"

        self.guessed_letters.add(letter)

        if letter in self.word:
            return "correct"

        self.remaining_attempts -= 1
        return "incorrect"

    def get_display_word(self):
        return " ".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.word
        )

    def is_won(self):
        return all(
            letter in self.guessed_letters
            for letter in self.word
        )

    def is_lost(self):
        return self.remaining_attempts <= 0

    def is_over(self):
        return self.is_won() or self.is_lost()

    def get_status(self):
        if self.is_won():
            return "won"
        if self.is_lost():
            return "lost"
        return "playing"
