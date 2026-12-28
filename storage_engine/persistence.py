import sqlite3, os, json, tempfile

class Storage:
    def __init__(self, db_path: str):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    def atomic_json(self, path: str, data: dict):
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path))
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f)
            os.fsync(f.fileno())
        os.replace(tmp, path)

    def evict(self, cache: dict, limit: int):
        while len(cache) > limit:
            cache.pop(next(iter(cache)))
