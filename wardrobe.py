
import json
import os

FILE_NAME = "wardrobe.json"


def load_wardrobe():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_wardrobe(items):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(items, file, ensure_ascii=False, indent=4)


def add_item(category, name):
    items = load_wardrobe()

    items.append({
        "category": category,
        "name": name
    })

    save_wardrobe(items)


def delete_item(index):
    items = load_wardrobe()

    if 0 <= index < len(items):
        items.pop(index)
        save_wardrobe(items)
