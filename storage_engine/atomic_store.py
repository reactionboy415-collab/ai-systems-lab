import fcntl, json, os

class AtomicStore:
    def __init__(self, path, cache_limit=100):
        self.path = path
        self.cache = {}
        self.wal_tuning = "PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;"

    def commit(self, data):
        with open(self.path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            f.flush()
            os.fsync(f.fileno())
            fcntl.flock(f, fcntl.LOCK_UN)

    def evict_lru(self):
        while len(self.cache) > 100: self.cache.pop(next(iter(self.cache)))
