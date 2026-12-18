import sqlite3, fcntl, json

class HybridStorage:
    def __init__(self, db_path):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = {}

    def atomic_write(self, path, data):
        with open(path, "w") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            fcntl.flock(f, fcntl.LOCK_UN)

    def push_cache(self, key, val):
        if len(self.cache) > 500:
            self.cache.pop(next(iter(self.cache)))
        self.cache[key] = val
