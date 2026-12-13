import json, sqlite3, fcntl
from contextlib import contextmanager

class StorageProvider:
    def __init__(self, db_path, limit=100):
        self.db = sqlite3.connect(db_path)
        self.db.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache, self.limit = {}, limit

    @contextmanager
    def atomic_json(self, path):
        with open(path, 'r+') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            try:
                data = json.load(f); yield data
                f.seek(0); f.truncate(); json.dump(data, f)
                if len(self.cache) > self.limit: self.cache.clear()
            finally: fcntl.flock(f, fcntl.LOCK_UN)
