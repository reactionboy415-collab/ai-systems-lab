import sqlite3

class SQLiteStorage:
    def __init__(self, path: str, cache_limit: int = 500):
        self.conn = sqlite3.connect(path, isolation_level=None)
        self.cache = {}
        self.limit = cache_limit
        self._tune_engine()

    def _tune_engine(self):
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.execute("PRAGMA synchronous=NORMAL")
        self.conn.execute(f"PRAGMA cache_size=-{self.limit * 64}")

    def set(self, key: str, value: str):
        if len(self.cache) >= self.limit:
            self.cache.pop(next(iter(self.cache)))
        self.cache[key] = value
        self.conn.execute("INSERT OR REPLACE INTO kv (k, v) VALUES (?, ?)", (key, value))
