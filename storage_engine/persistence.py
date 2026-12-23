import sqlite3, json, os

class StorageEngine:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)
        [self.conn.execute(p) for p in ("PRAGMA journal_mode=WAL;", "PRAGMA synchronous=NORMAL;")]

    def atomic_write(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            json.dump(data, f)
        os.replace(tmp, path)

    def evict_cache(self, limit=100):
        query = "DELETE FROM cache WHERE rowid NOT IN (SELECT rowid FROM cache ORDER BY ts DESC LIMIT ?)"
        self.conn.execute(query, (limit,))
        self.conn.commit()
