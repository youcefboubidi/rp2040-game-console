# highscore.py
"""
Manages loading and saving highscores using JSON files.
"""
import ujson

def load(game_key):
    """Loads highscore from a JSON file."""
    filename = f"{game_key}_hs.json"
    try:
        with open(filename, 'r') as f:
            return ujson.load(f)
    except (OSError, ValueError):
        # File not found or corrupt, return default
        return {"score": 0, "name": "N/A"}

def save(game_key, score, name):
    """Saves highscore to a JSON file."""
    filename = f"{game_key}_hs.json"
    data = {"score": score, "name": name}
    with open(filename, 'w') as f:
        ujson.dump(data, f)