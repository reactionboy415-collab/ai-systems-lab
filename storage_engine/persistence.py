import sqlite3, json, os

class StorageCore:
    def __init__(self, db_path, limit=50):
        self.cache, self.limit = {}, limit
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")

    def evict_put(self, key, val):
        if len(self.cache) >= self.limit:
            self.cache.pop(next(iter(self.cache)))
        self.cache[key] = val

    def atomic_write(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f: json.dump(data, f)
        os.replace(tmp, path)
