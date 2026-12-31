import sqlite3, os, json, fcntl

class StorageEngine:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")

    def write_atomic_json(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            os.fsync(f.fileno())
        os.replace(tmp, path)

    def evict_lru(self, cache, limit=1000):
        while len(cache) > limit: cache.pop(next(iter(cache)))
