import json, os, sqlite3, collections

class HybridStore:
    def __init__(self, db_path, cap=1024):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")
        self.cache = collections.OrderedDict()
        self.cap = cap

    def persist_atomic(self, path, data):
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, 'w') as f: 
            json.dump(data, f)
        os.replace(tmp, path)

    def cache_put(self, key, val):
        if key in self.cache: self.cache.move_to_end(key)
        self.cache[key] = val
        if len(self.cache) > self.cap: self.cache.popitem(last=False)
