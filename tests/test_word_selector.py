
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from hangman.core import word_selector


class TestWordSelector(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.words_file = Path(self.temp_dir.name) / "words.json"

        self.sample_words = {
            "animals": {
                "easy": ["bear", "lion"],
                "medium": ["monkey", "rabbit"],
                "hard": ["elephant", "crocodile"]
            },
            "technology": {
                "easy": ["code", "data"],
                "medium": ["python", "laptop"],
                "hard": ["algorithm", "database"]
            }
        }

        self.words_file.write_text(
            json.dumps(self.sample_words),
            encoding="utf-8"
        )

        self.file_patch = patch(
            "hangman.core.word_selector.DATA_FILE",
            self.words_file
        )
        self.file_patch.start()

    def tearDown(self):
        self.file_patch.stop()
        self.temp_dir.cleanup()

    def test_load_words(self):
        words = word_selector.load_words()

        self.assertEqual(words, self.sample_words)

    def test_get_categories(self):
        categories = word_selector.get_categories()

        self.assertEqual(categories, ["animals", "technology"])

    def test_get_random_word(self):
        with patch(
            "hangman.core.word_selector.random.choice",
            return_value="bear"
        ):
            word = word_selector.get_random_word("easy", "animals")

        self.assertEqual(word, "bear")

    def test_difficulty_is_case_insensitive(self):
        with patch(
            "hangman.core.word_selector.random.choice",
            return_value="python"
        ):
            word = word_selector.get_random_word("MEDIUM", "technology")

        self.assertEqual(word, "python")

    def test_category_is_case_insensitive(self):
        with patch(
            "hangman.core.word_selector.random.choice",
            return_value="lion"
        ):
            word = word_selector.get_random_word("easy", "ANIMALS")

        self.assertEqual(word, "lion")

    def test_random_category_selection(self):
        with patch(
            "hangman.core.word_selector.random.choice",
            side_effect=["animals", "bear"]
        ):
            word = word_selector.get_random_word("easy", "random")

        self.assertEqual(word, "bear")

    def test_invalid_difficulty(self):
        with self.assertRaises(ValueError):
            word_selector.get_random_word("expert", "animals")

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            word_selector.get_random_word("easy", "sports")

    def test_missing_words_file(self):
        self.words_file.unlink()

        with self.assertRaises(RuntimeError):
            word_selector.load_words()

    def test_invalid_json_file(self):
        self.words_file.write_text(
            "{invalid json",
            encoding="utf-8"
        )

        with self.assertRaises(RuntimeError):
            word_selector.load_words()


if __name__ == "__main__":
    unittest.main()
