import sqlite3, json, os

class StorageCore:
    def __init__(self, db_path=":memory:"):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")

    def atomic_json_write(self, path, data):
        tmp_path = f"{path}.tmp"
        with open(tmp_path, 'w') as f:
            json.dump(data, f)
        os.replace(tmp_path, path)

    def apply_eviction(self, cache, limit=1000):
        while len(cache) > limit:
            cache.pop(next(iter(cache)))
