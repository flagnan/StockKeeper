import json
import os
from models import Item


class Storage:
    def __init__(self, filename="data.json"):
        self.filename = filename

    def load_data(self) -> list:
        if not os.path.exists(self.filename):
            return []

        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return [Item.from_dict(item_data) for item_data in data]
        except (json.JSONDecodeError, KeyError):
            return []

    def save_data(self, items: list) -> None:
        with open(self.filename, 'w', encoding='utf-8') as file:
            data = [item.to_dict() for item in items]
            json.dump(data, file, ensure_ascii=False, indent=4)
