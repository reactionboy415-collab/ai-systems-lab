import sqlite3, json, collections

class AtomicStorage:
    def __init__(self, path="data.db", limit=100):
        self.conn = sqlite3.connect(path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")
        self.conn.execute("CREATE TABLE IF NOT EXISTS store (k TEXT PRIMARY KEY, v TEXT)")
        self.cache = collections.OrderedDict()
        self.limit = limit

    def set(self, key, value):
        if len(self.cache) >= self.limit:
            self.cache.popitem(last=False)
        self.cache[key] = value
        self.conn.execute("INSERT OR REPLACE INTO store VALUES (?, ?)", (key, json.dumps(value)))
