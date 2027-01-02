import sqlite3, fcntl, json

class AtomicEngine:
    def __init__(self, db_path):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = {}

    def write_json(self, path, data):
        with open(path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            fcntl.flock(f, fcntl.LOCK_UN)

    def cached_get(self, key, limit=100):
        if len(self.cache) >= limit: self.cache.pop(next(iter(self.cache)))
        return self.cache.get(key)
