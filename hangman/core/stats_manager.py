
import json
from pathlib import Path


STATS_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "player_stats.json"
)


DEFAULT_STATS = {
    "games_played": 0,
    "wins": 0,
    "losses": 0,
    "score": 0,
    "high_score": 0,
    "current_streak": 0,
    "best_streak": 0
}


def load_stats():
    """Load saved player statistics."""
    if not STATS_FILE.exists():
        return DEFAULT_STATS.copy()

    try:
        with open(STATS_FILE, "r", encoding="utf-8") as file:
            saved_stats = json.load(file)

        if not isinstance(saved_stats, dict):
            raise ValueError("Statistics data must be a JSON object.")

        stats = DEFAULT_STATS.copy()
        stats.update(saved_stats)

        for key, default_value in DEFAULT_STATS.items():
            value = stats[key]

            if type(value) is not int or value < 0:
                raise ValueError(f"Invalid statistics value: {key}")

        return stats

    except (json.JSONDecodeError, OSError, ValueError):
        return DEFAULT_STATS.copy()


def save_stats(stats):
    """Save player statistics to the JSON file."""
    STATS_FILE.parent.mkdir(parents=True, exist_ok=True)

    temporary_file = STATS_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(stats, file, indent=4)

    temporary_file.replace(STATS_FILE)


def record_game(won):
    """Record a completed game and update player statistics."""
    stats = load_stats()

    stats["games_played"] += 1

    if won:
        stats["wins"] += 1
        stats["score"] += 1
        stats["current_streak"] += 1

        stats["best_streak"] = max(
            stats["best_streak"],
            stats["current_streak"]
        )

        stats["high_score"] = max(
            stats["high_score"],
            stats["score"]
        )

    else:
        stats["losses"] += 1
        stats["current_streak"] = 0

    save_stats(stats)
    return stats


def get_win_percentage(stats=None):
    """Calculate the player's win percentage."""
    if stats is None:
        stats = load_stats()

    games = stats["games_played"]

    if games == 0:
        return 0.0

    return round((stats["wins"] / games) * 100, 1)


def reset_stats():
    """Reset all saved player statistics."""
    save_stats(DEFAULT_STATS.copy())


if __name__ == "__main__":
    stats = load_stats()

    print("Player Statistics")
    print("-----------------")
    print("Games played:", stats["games_played"])
    print("Wins:", stats["wins"])
    print("Losses:", stats["losses"])
    print("Score:", stats["score"])
    print("High score:", stats["high_score"])
    print("Win percentage:", get_win_percentage(stats))
    print("Best streak:", stats["best_streak"])
