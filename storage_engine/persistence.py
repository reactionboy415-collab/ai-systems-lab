import sqlite3, json, os

def configure_sqlite(db_path: str):
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")

def atomic_json_save(filename: str, payload: dict):
    tmp = f"{filename}.{os.getpid()}.tmp"
    with open(tmp, 'w') as f:
        json.dump(payload, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, filename)

def prune_cache(cache: dict, capacity: int):
    while len(cache) > capacity:
        cache.pop(next(iter(cache)))
