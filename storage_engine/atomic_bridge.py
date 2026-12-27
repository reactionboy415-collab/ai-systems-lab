import sqlite3, fcntl, collections

class AtomicStore:
    def __init__(self, db_path, cache_size=64):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.cache = collections.OrderedDict()
        self.size = cache_size

    def sync_put(self, key, payload):
        with open(f"{key}.lock", "w") as lockfile:
            fcntl.flock(lockfile, fcntl.LOCK_EX)
            if len(self.cache) >= self.size:
                self.cache.popitem(last=False)
            self.cache[key] = payload
            self.db.execute("INSERT OR REPLACE INTO data VALUES (?, ?)", (key, payload))
            self.db.commit()
