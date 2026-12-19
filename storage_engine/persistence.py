import json, os, sqlite3
from collections import OrderedDict

class Engine:
    def __init__(self, path, limit=100):
        self.path, self.cache, self.limit = path, OrderedDict(), limit
        self.db = sqlite3.connect("meta.db", isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    def save_atomic(self, data):
        tmp = f"{self.path}.tmp"
        with open(tmp, 'w') as f: json.dump(data, f)
        os.replace(tmp, self.path)  # Atomic rename swap

    def get(self, key):
        if key in self.cache: self.cache.move_to_end(key)
        if len(self.cache) > self.limit: self.cache.popitem(last=False)
        return self.cache.get(key)
