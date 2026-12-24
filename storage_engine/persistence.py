import sqlite3, json, os

def init_optimized_db(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=NORMAL")
    return db

def atomic_write_json(path, data):
    temp_path = f"{path}.tmp"
    with open(temp_path, 'w') as f:
        json.dump(data, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp_path, path)

def enforce_lru(cache, limit):
    while len(cache) > limit: cache.pop(next(iter(cache)))
