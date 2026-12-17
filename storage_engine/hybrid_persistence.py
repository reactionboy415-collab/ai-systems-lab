import sqlite3, json, fcntl

class HybridStorage:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")

    def atomic_write(self, path, data):
        with open(path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            f.flush()
            fcntl.flock(f, fcntl.LOCK_UN)

    def prune_cache(self, cache, limit):
        while len(cache) > limit:
            cache.pop(next(iter(cache)))
