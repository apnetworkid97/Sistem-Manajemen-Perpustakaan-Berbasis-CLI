"""
====================================================
File : json_storage.py

Persistence Layer

Menyimpan dan membaca data JSON.

====================================================
"""

import json
import os


class JsonStorage:

    DATA_FOLDER = "data"

    def __init__(self):

        os.makedirs(self.DATA_FOLDER, exist_ok=True)

    # ==========================================
    # SAVE
    # ==========================================

    def save(self, filename, data):

        filepath = os.path.join(self.DATA_FOLDER, filename)

        with open(filepath, "w", encoding="utf-8") as file:

            json.dump(data, file, indent=4, ensure_ascii=False)

    # ==========================================
    # LOAD
    # ==========================================

    def load(self, filename):

        filepath = os.path.join(self.DATA_FOLDER, filename)

        if not os.path.exists(filepath):

            return []

        if os.path.getsize(filepath) == 0:

            return []

        with open(filepath, "r", encoding="utf-8") as file:

            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
