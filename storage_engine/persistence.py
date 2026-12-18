import os, json, sqlite3

def atomic_write_json(path, data):
    tmp = f"{path}.tmp"
    with open(tmp, 'w') as f:
        json.dump(data, f)
    os.replace(tmp, path)

def init_optimized_db(db_path):
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")
    return db

def evict_lru_cache(cache, limit=1000):
    while len(cache) > limit:
        cache.pop(next(iter(cache)))
