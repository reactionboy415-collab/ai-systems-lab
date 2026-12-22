import sqlite3, json, os

class HybridStore:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")

    def save_atomic(self, path, data):
        temp_path = f"{path}.tmp"
        with open(temp_path, 'w') as f:
            json.dump(data, f)
        os.replace(temp_path, path)

    def manage_cache(self, cache, key, value, limit=100):
        if len(cache) >= limit:
            cache.pop(next(iter(cache)))
        cache[key] = value
