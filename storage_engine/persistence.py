import sqlite3, os, json
from collections import OrderedDict
class StorageEngine:
    def __init__(self, db_path, cache_size=100):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")
        self.cache = OrderedDict()
        self.cache_size = cache_size
    def atomic_write_json(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, "w") as f:
            json.dump(data, f)
        os.replace(tmp, path)
        self.cache[path] = data
        if len(self.cache) > self.cache_size:
            self.cache.popitem(last=False)
