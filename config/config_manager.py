import json
from pathlib import Path

CONFIG_PATH = Path("config/settings.json")

def load_settings():
    if not CONFIG_PATH.exists():
        return {}
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def save_settings(data):
    with open(CONFIG_PATH, "w") as f:
        json.dump(data, f, indent=4)
