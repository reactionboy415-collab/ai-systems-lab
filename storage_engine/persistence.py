import sqlite3, json, os

def init_db(path=":memory:"):
    db = sqlite3.connect(path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")
    return db

def atomic_write(path, data):
    tmp = f"{path}.tmp"
    with open(tmp, "w") as f:
        json.dump(data, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)

def evict_cache(cache, limit=100):
    while len(cache) > limit:
        cache.pop(next(iter(cache)))
