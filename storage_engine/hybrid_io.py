import sqlite3, json, fcntl
from collections import OrderedDict

class StorageEngine:
    def __init__(self, db_path, limit=100):
        self.conn = sqlite3.connect(db_path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache, self.limit = OrderedDict(), limit

    def atomic_json_dump(self, path, data):
        with open(path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            f.flush()

    def put_cache(self, key, val):
        self.cache[key] = val
        if len(self.cache) > self.limit:
            self.cache.popitem(last=False)
