import sqlite3, json, os, collections

class HybridStore:
    def __init__(self, db_path, cache_limit=500):
        self.conn = sqlite3.connect(db_path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = collections.OrderedDict()
        self.limit = cache_limit

    def save_json_atomic(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f: json.dump(data, f)
        os.replace(tmp, path)  # Atomic filesystem rename

    def cache_set(self, key, val):
        if len(self.cache) >= self.limit: self.cache.popitem(last=False)
        self.cache[key] = val
