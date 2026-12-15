
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from hangman.core import stats_manager


class TestStatsManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.stats_file = Path(self.temp_dir.name) / "player_stats.json"

        self.file_patch = patch(
            "hangman.core.stats_manager.STATS_FILE",
            self.stats_file
        )
        self.file_patch.start()

    def tearDown(self):
        self.file_patch.stop()
        self.temp_dir.cleanup()

    def test_load_default_stats(self):
        stats = stats_manager.load_stats()

        self.assertEqual(stats["games_played"], 0)
        self.assertEqual(stats["wins"], 0)
        self.assertEqual(stats["losses"], 0)
        self.assertEqual(stats["score"], 0)

    def test_save_and_load_stats(self):
        stats = stats_manager.DEFAULT_STATS.copy()
        stats["games_played"] = 5
        stats["wins"] = 3
        stats["losses"] = 2

        stats_manager.save_stats(stats)
        loaded_stats = stats_manager.load_stats()

        self.assertEqual(loaded_stats, stats)

    def test_record_win(self):
        stats = stats_manager.record_game(True)

        self.assertEqual(stats["games_played"], 1)
        self.assertEqual(stats["wins"], 1)
        self.assertEqual(stats["losses"], 0)
        self.assertEqual(stats["score"], 1)
        self.assertEqual(stats["current_streak"], 1)
        self.assertEqual(stats["best_streak"], 1)
        self.assertEqual(stats["high_score"], 1)

    def test_record_loss(self):
        stats = stats_manager.record_game(False)

        self.assertEqual(stats["games_played"], 1)
        self.assertEqual(stats["wins"], 0)
        self.assertEqual(stats["losses"], 1)
        self.assertEqual(stats["current_streak"], 0)

    def test_multiple_wins_update_streak(self):
        stats_manager.record_game(True)
        stats_manager.record_game(True)
        stats = stats_manager.record_game(True)

        self.assertEqual(stats["current_streak"], 3)
        self.assertEqual(stats["best_streak"], 3)
        self.assertEqual(stats["score"], 3)

    def test_loss_resets_current_streak(self):
        stats_manager.record_game(True)
        stats_manager.record_game(True)
        stats = stats_manager.record_game(False)

        self.assertEqual(stats["current_streak"], 0)
        self.assertEqual(stats["best_streak"], 2)

    def test_win_percentage(self):
        stats_manager.record_game(True)
        stats_manager.record_game(True)
        stats_manager.record_game(False)
        stats_manager.record_game(False)

        percentage = stats_manager.get_win_percentage()

        self.assertEqual(percentage, 50.0)

    def test_win_percentage_with_no_games(self):
        percentage = stats_manager.get_win_percentage()

        self.assertEqual(percentage, 0.0)

    def test_reset_stats(self):
        stats_manager.record_game(True)
        stats_manager.record_game(False)

        stats_manager.reset_stats()
        stats = stats_manager.load_stats()

        self.assertEqual(stats, stats_manager.DEFAULT_STATS)

    def test_invalid_json_returns_default_stats(self):
        self.stats_file.write_text(
            "{invalid json",
            encoding="utf-8"
        )

        stats = stats_manager.load_stats()

        self.assertEqual(stats, stats_manager.DEFAULT_STATS)

    def test_invalid_stats_values_return_defaults(self):
        invalid_stats = stats_manager.DEFAULT_STATS.copy()
        invalid_stats["wins"] = -5

        self.stats_file.write_text(
            json.dumps(invalid_stats),
            encoding="utf-8"
        )

        stats = stats_manager.load_stats()

        self.assertEqual(stats, stats_manager.DEFAULT_STATS)


if __name__ == "__main__":
    unittest.main()
