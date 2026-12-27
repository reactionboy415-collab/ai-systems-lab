import sqlite3, fcntl, json, collections
class AtomicStore:
    def __init__(self, db_path, cache_size=128):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")
        self.cache = collections.OrderedDict()
        self.limit = cache_size
    def write_atomic(self, path, data):
        with open(path, 'w') as f:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
            json.dump(data, f)
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)
    def cache_set(self, key, value):
        self.cache[key] = value
        if len(self.cache) > self.limit: self.cache.popitem(last=False)
