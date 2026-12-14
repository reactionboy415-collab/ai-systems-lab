import sqlite3, fcntl, json, collections

class HybridStorage:
    def __init__(self, db_path, cache_limit=100):
        self.db = sqlite3.connect(db_path)
        self.db.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache, self.limit = collections.OrderedDict(), cache_limit

    def persist_atomic(self, path, data):
        with open(path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            fcntl.flock(f, fcntl.LOCK_UN)

    def put_cache(self, key, value):
        if key in self.cache: self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.limit: self.cache.popitem(last=False)
