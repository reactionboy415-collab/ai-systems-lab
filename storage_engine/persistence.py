import sqlite3, fcntl, json

def init_storage(db_path):
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=NORMAL")
    return db

def atomic_save(path, data):
    with open(path, 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        fcntl.flock(f, fcntl.LOCK_UN)

class LocalCache(dict):
    def put(self, key, val, limit=100):
        if len(self) >= limit:
            self.pop(next(iter(self)))
        self[key] = val
