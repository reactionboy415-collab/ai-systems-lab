import sqlite3, fcntl, json, os

class StorageEngine:
    def __init__(self, db_path):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")

    def atomic_save(self, path, data):
        with open(path, "w") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            os.fsync(f.fileno())

    def evict_fifo(self, cache, max_size):
        while len(cache) > max_size:
            cache.pop(next(iter(cache)))
