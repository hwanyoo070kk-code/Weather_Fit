
import json
import os
from datetime import datetime

FILE_NAME = "history.json"


def load_history():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_history(weather, outfit):
    history = load_history()

    record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "city": weather["city"],
        "temperature": weather["temperature"],
        "feels_like": weather["feels_like"],
        "description": weather["description"],
        "top": outfit["top"],
        "bottom": outfit["bottom"],
        "outer": outfit["outer"],
        "shoes": outfit["shoes"],
        "extra": outfit["extra"]
    }

    history.insert(0, record)

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)


def delete_history(index):
    history = load_history()

    if 0 <= index < len(history):
        history.pop(index)

        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(history, file, ensure_ascii=False, indent=4)


def clear_history():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump([], file, ensure_ascii=False, indent=4)
