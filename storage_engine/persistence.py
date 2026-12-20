import sqlite3, os, json
from functools import lru_cache

class StorageProvider:
    def __init__(self, db_path: str):
        self.db_path = db_path

    @lru_cache(maxsize=32)
    def get_conn(self):
        conn = sqlite3.connect(self.db_path, timeout=5)
        conn.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        return conn

    def atomic_json_write(self, target_path: str, payload: dict):
        temp_file = f"{target_path}.{os.getpid()}.tmp"
        with open(temp_file, "w") as f:
            json.dump(payload, f, indent=2)
        os.replace(temp_file, target_path)
