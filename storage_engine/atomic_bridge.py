import json, sqlite3, os, fcntl

def atomic_json_write(path, data):
    with open(path, 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        f.flush(); os.fsync(f.fileno())

def tune_sqlite(conn):
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA cache_size=-64000")

class SimpleCache:
    def __init__(self, limit=100):
        self.cache = {}
        self.limit = limit
    def put(self, key, val):
        if len(self.cache) >= self.limit:
            self.cache.pop(next(iter(self.cache)))
        self.cache[key] = val
