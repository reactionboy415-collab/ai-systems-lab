import sqlite3, os, json
from collections import OrderedDict

class StorageCore:
    def __init__(self, db_path, limit=100):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=NORMAL")
        self.cache, self.limit = OrderedDict(), limit

    def persist_atomic(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f: json.dump(data, f)
        os.replace(tmp, path)

    def cache_put(self, key, value):
        if len(self.cache) >= self.limit: self.cache.popitem(last=False)
        self.cache[key] = value
