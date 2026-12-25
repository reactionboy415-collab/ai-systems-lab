import sqlite3, json, os
from functools import lru_cache

class HybridEngine:
    def __init__(self, db_path="cache.db"):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    @lru_cache(maxsize=512)
    def get_cached_query(self, sql, params=()):
        return self.db.execute(sql, params).fetchone()

    def atomic_write(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f: json.dump(data, f)
        os.replace(tmp, path)

    def clear_cache(self): 
        self.get_cached_query.cache_clear()
