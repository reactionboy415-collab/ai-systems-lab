import sqlite3, collections

class StorageCore:
    def __init__(self, dsn: str, capacity: int = 1024):
        self.conn = sqlite3.connect(dsn, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")
        self.conn.execute("CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)")
        self.cache = collections.OrderedDict()
        self.capacity = capacity

    def commit(self, key: str, data: str):
        if key in self.cache: self.cache.move_to_end(key)
        self.cache[key] = data
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
        self.conn.execute("INSERT OR REPLACE INTO kv (k, v) VALUES (?, ?)", (key, data))
