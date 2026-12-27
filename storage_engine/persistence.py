import json, os, sqlite3
from collections import OrderedDict

class HybridStorage:
    def __init__(self, db_path, cache_limit=128):
        self.cache = OrderedDict()
        self.limit = cache_limit
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    def atomic_save_json(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            json.dump(data, f)
        os.replace(tmp, path)
        self.cache[path] = data
        if len(self.cache) > self.limit:
            self.cache.popitem(last=False)
