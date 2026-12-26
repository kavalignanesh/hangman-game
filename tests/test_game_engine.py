
import unittest

from hangman.core.game_engine import HangmanGame


class TestHangmanGame(unittest.TestCase):

    def setUp(self):
        self.game = HangmanGame("python")

    def test_rejects_invalid_game_configuration(self):
        for word in ("", "two words", "word1", None):
            with self.subTest(word=word), self.assertRaises(ValueError):
                HangmanGame(word)
        for attempts in (0, -1, 1.5, True):
            with self.subTest(attempts=attempts), self.assertRaises(ValueError):
                HangmanGame("python", max_attempts=attempts)

    def test_initial_game_state(self):
        self.assertEqual(self.game.word, "python")
        self.assertEqual(self.game.remaining_attempts, 6)
        self.assertEqual(self.game.guessed_letters, set())
        self.assertEqual(self.game.get_status(), "playing")

    def test_initial_display_word(self):
        self.assertEqual(self.game.get_display_word(), "_ _ _ _ _ _")

    def test_correct_guess(self):
        result = self.game.guess("p")

        self.assertEqual(result, "correct")
        self.assertEqual(self.game.get_display_word(), "p _ _ _ _ _")
        self.assertEqual(self.game.remaining_attempts, 6)

    def test_incorrect_guess(self):
        result = self.game.guess("z")

        self.assertEqual(result, "incorrect")
        self.assertEqual(self.game.remaining_attempts, 5)

    def test_duplicate_guess(self):
        self.game.guess("p")
        result = self.game.guess("p")

        self.assertEqual(result, "duplicate")
        self.assertEqual(self.game.remaining_attempts, 6)

    def test_invalid_guess(self):
        for invalid_input in ("", "ab", "1", "@"):
            with self.subTest(invalid_input=invalid_input):
                result = self.game.guess(invalid_input)
                self.assertEqual(result, "invalid")

        self.assertEqual(self.game.remaining_attempts, 6)

    def test_uppercase_guess(self):
        result = self.game.guess("P")

        self.assertEqual(result, "correct")
        self.assertIn("p", self.game.guessed_letters)

    def test_winning_game(self):
        for letter in "python":
            self.game.guess(letter)

        self.assertTrue(self.game.is_won())
        self.assertTrue(self.game.is_over())
        self.assertEqual(self.game.get_status(), "won")

    def test_losing_game(self):
        for letter in "abcdef":
            self.game.guess(letter)

        self.assertTrue(self.game.is_lost())
        self.assertTrue(self.game.is_over())
        self.assertEqual(self.game.get_status(), "lost")
        self.assertEqual(self.game.remaining_attempts, 0)

    def test_guess_after_game_is_won(self):
        for letter in "python":
            self.game.guess(letter)

        result = self.game.guess("z")
        self.assertEqual(result, "finished")

    def test_guess_after_game_is_lost(self):
        for letter in "abcdef":
            self.game.guess(letter)

        result = self.game.guess("z")
        self.assertEqual(result, "finished")

    def test_repeated_letters_in_word(self):
        game = HangmanGame("letter")
        game.guess("t")

        self.assertEqual(game.get_display_word(), "_ _ t t _ _")


if __name__ == "__main__":
    unittest.main()
