import sqlite3, json, fcntl
from collections import OrderedDict
class StorageNode:
    def __init__(self, db_path, cache_size=100):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache, self.limit = OrderedDict(), cache_size
    def atomic_write(self, path, data):
        with open(path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            f.flush(); fcntl.flock(f, fcntl.LOCK_UN)
    def cache_set(self, key, val):
        if key in self.cache: self.cache.move_to_end(key)
        self.cache[key] = val
        if len(self.cache) > self.limit: self.cache.popitem(last=False)
