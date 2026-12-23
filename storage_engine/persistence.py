import sqlite3, os, json
from collections import OrderedDict

class StorageProvider:
    def __init__(self, db_path, limit=100):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=NORMAL")
        self.cache = OrderedDict()
        self.limit = limit

    def save_json(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f: json.dump(data, f)
        os.replace(tmp, path)

    def cache_set(self, k, v):
        self.cache[k] = v
        if len(self.cache) > self.limit:
            self.cache.popitem(last=False)
