import sqlite3, os, json

class FastStorage:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = {}

    def atomic_save(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            json.dump(data, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)

    def cache_put(self, key, val, limit=100):
        if len(self.cache) >= limit: self.cache.pop(next(iter(self.cache)))
        self.cache[key] = val
