# memory.py

import json
from pathlib import Path

MEMORY_FILE = Path("state/memory.json")


class MemoryStore:

    def __init__(self):
        MEMORY_FILE.parent.mkdir(exist_ok=True)

    def load(self):

        if not MEMORY_FILE.exists():
            return {}

        with open(MEMORY_FILE, "r") as f:
            return json.load(f)

    def save(self, data):

        with open(MEMORY_FILE, "w") as f:
            json.dump(data, f, indent=2)

    def remember(self, key, value):

        data = self.load()
        data[key] = value
        self.save(data)

    def recall(self, key):

        return self.load().get(key)
