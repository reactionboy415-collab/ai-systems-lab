import os, json, sqlite3

class StorageEngine:
    def __init__(self, db_path="data.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")
        self.cache = {}

    def atomic_write_json(self, data, path="state.json"):
        temp_path = f"{path}.tmp"
        with open(temp_path, 'w') as f: json.dump(data, f)
        os.replace(temp_path, path)

    def update_cache(self, key, value, limit=128):
        if len(self.cache) >= limit:
            self.cache.pop(next(iter(self.cache)))
        self.cache[key] = value
