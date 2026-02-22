import json
import os

SAVE_FILE = "save_data.json"


# Default structure
DEFAULT_DATA = {
    "coins": 0,
    "highscore": 0,
    "invincible": 0,
    "double": 0,
    "level_stars": {},
     "max_unlocked_level": 1
}


def load_data():
    if not os.path.exists(SAVE_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()

    with open(SAVE_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=4)


def update_value(key, value):
    data = load_data()
    data[key] = value
    save_data(data)


def get_value(key):
    data = load_data()
    return data.get(key, 0)
    
def get_level_stars(level):
    data = load_data()
    stars_dict = data.get("level_stars", {})
    return stars_dict.get(str(level), 0)
    
def update_level_stars(level, stars):
    data = load_data()
    stars_dict = data.get("level_stars", {})

    level = str(level)

    old_stars = stars_dict.get(level, 0)

    # save only highest stars
    if stars > old_stars:
        stars_dict[level] = stars
        data["level_stars"] = stars_dict
        save_data(data)

def get_max_unlocked_level():
    data = load_data()
    return data.get("max_unlocked_level", 1)


def unlock_next_level(current_level):
    data = load_data()

    max_level = data.get("max_unlocked_level", 1)

    # only increase, never decrease
    if current_level >= max_level:
        data["max_unlocked_level"] = current_level + 1
        save_data(data)