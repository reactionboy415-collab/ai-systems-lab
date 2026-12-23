import sqlite3, json, fcntl, os

def optimize_sqlite(conn):
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA cache_size=-64000;")

def atomic_write_json(file_path, data):
    temp_file = f"{file_path}.tmp"
    with open(temp_file, 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp_file, file_path)

def lru_evict(cache, limit):
    while len(cache) > limit: cache.pop(next(iter(cache)))
