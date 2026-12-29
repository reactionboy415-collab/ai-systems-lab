import sqlite3, json, os
from collections import OrderedDict

class StorageEngine:
    def __init__(self, db_path, cache_limit=128):
        self.conn = sqlite3.connect(db_path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = OrderedDict()
        self.limit = cache_limit

    def atomic_save(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f: json.dump(data, f)
        os.replace(tmp, path)

    def get_cached(self, key, loader_func):
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        result = loader_func()
        if len(self.cache) >= self.limit: self.cache.popitem(last=False)
        self.cache[key] = result
        return result
