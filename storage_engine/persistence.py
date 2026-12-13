import sqlite3, json, os
from functools import lru_cache

class Engine:
    def __init__(self, db_path="data.db"):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")

    @lru_cache(maxsize=128)
    def get_config(self, key):
        res = self.db.execute("SELECT val FROM cfg WHERE key=?", (key,)).fetchone()
        return res[0] if res else None

    def atomic_write(self, data, path="state.json"):
        temp = f"{path}.tmp"
        with open(temp, "w") as f:
            json.dump(data, f)
        os.replace(temp, path)
