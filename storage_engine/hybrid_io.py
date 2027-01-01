import sqlite3, json, os
from collections import OrderedDict

class HybridStorage:
    def __init__(self, db_path, cache_size=100):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = OrderedDict()
        self.cache_size = cache_size

    def atomic_write(self, path, data):
        temp_path = f"{path}.tmp"
        with open(temp_path, 'w') as f:
            json.dump(data, f)
        os.replace(temp_path, path)  # Atomic filesystem swap
        self.cache[path] = data
        if len(self.cache) > self.cache_size:
            self.cache.popitem(last=False)  # LRU Eviction
