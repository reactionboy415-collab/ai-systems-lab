import sqlite3, fcntl, json

def tune_sqlite(conn):
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA cache_size=-64000;")

def atomic_write(path, data):
    with open(path, 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)

def evict_lru(cache, limit=500):
    while len(cache) > limit:
        cache.pop(next(iter(cache)))
