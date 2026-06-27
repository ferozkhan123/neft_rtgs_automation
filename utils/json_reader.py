import json
from pathlib import Path


class JsonReader:
    BASE_DIR = Path(__file__).resolve().parent.parent

    @staticmethod
    def load_json(file_path):
        """Load JSON data from file"""

        full_path = JsonReader.BASE_DIR / file_path

        with open(full_path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def save_json(file_path, data):
        """Save JSON data to file"""

        full_path = JsonReader.BASE_DIR / file_path

        with open(full_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)