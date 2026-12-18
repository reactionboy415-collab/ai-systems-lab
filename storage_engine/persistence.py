import sqlite3, json, os
from collections import OrderedDict

class StorageProvider:
    def __init__(self, db_path="app.db", cache_limit=128):
        self.conn = sqlite3.connect(db_path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = OrderedDict()
        self.limit = cache_limit

    def persist_json_atomic(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            json.dump(data, f)
            f.flush(); os.fsync(f.fileno())
        os.replace(tmp, path)

    def cache_put(self, key, val):
        if key not in self.cache and len(self.cache) >= self.limit:
            self.cache.popitem(last=False)
        self.cache[key] = val
