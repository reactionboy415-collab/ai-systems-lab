import json, fcntl, sqlite3
from contextlib import contextmanager

@contextmanager
def atomic_write_json(path, data):
    with open(path, 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)

def optimize_sqlite(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA cache_size=-64000;")  # 64MB Cache Eviction Limit
    return conn
