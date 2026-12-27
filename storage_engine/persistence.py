import sqlite3, json, fcntl

def apply_tuning(conn):
    conn.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

def atomic_write(path, delta, cache):
    with open(path, "r+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        store = json.load(f) | delta
        f.seek(0)
        f.truncate()
        json.dump(store, f)
        if len(cache) >= 128: 
            cache.pop(next(iter(cache)))
        cache[path] = store
        fcntl.flock(f, fcntl.LOCK_UN)
