import sqlite3, fcntl, json, os
def configure_db(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")
    return db
def atomic_write(path, data):
    with open(path, "w+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        tmp = f"{path}.tmp"
        with open(tmp, "w") as tf:
            json.dump(data, tf)
        os.replace(tmp, path)
def evict_lru(cache, limit=100):
    while len(cache) > limit:
        cache.pop(next(iter(cache)))
