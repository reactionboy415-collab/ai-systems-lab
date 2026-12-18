import sqlite3, os, json
from collections import OrderedDict

class Engine:
    def __init__(self, db_path, limit=100):
        self.conn = sqlite3.connect(db_path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = OrderedDict()
        self.limit = limit

    def persist_json(self, path, data):
        temp_path = f"{path}.tmp"
        with open(temp_path, "w") as f: json.dump(data, f)
        os.replace(temp_path, path)

    def cache_set(self, key, value):
        if len(self.cache) >= self.limit: self.cache.popitem(last=False)
        self.cache[key] = value
