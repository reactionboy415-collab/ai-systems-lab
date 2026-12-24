import sqlite3, os, json

class DataEngine:
    def __init__(self, db_path="data.db"):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")
        self.cache = {}

    def atomic_write(self, path, payload):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            json.dump(payload, f)
        os.replace(tmp, path)

    def evict(self, limit=100):
        while len(self.cache) > limit:
            self.cache.pop(next(iter(self.cache)))
