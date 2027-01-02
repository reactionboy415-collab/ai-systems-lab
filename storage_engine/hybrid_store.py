import json, sqlite3, fcntl, collections

class HybridEngine:
    def __init__(self, path, limit=100):
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache, self.limit = collections.OrderedDict(), limit

    def atomic_write(self, path, data):
        with open(path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            fcntl.flock(f, fcntl.LOCK_UN)

    def cache_set(self, k, v):
        if len(self.cache) >= self.limit: 
            self.cache.popitem(last=False)
        self.cache[k] = v
