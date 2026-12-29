import sqlite3, json, fcntl
from functools import lru_cache

def init_db(path: str):
    db = sqlite3.connect(path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")
    return db

@lru_cache(maxsize=1024)
def fetch_evictable(db, query):
    return db.execute(query).fetchall()

def atomic_save(path: str, data: dict):
    with open(path, 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)
