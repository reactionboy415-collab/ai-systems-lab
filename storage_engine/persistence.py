import sqlite3, json, os, tempfile
def optimize_persistence(db_path, json_path, data):
    # Enable SQLite WAL and tuned cache eviction
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute("PRAGMA cache_size=-64000;")
    # Atomic JSON persistence using tempfile swap
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(json_path))
    try:
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, json_path)
    except Exception:
        if os.path.exists(tmp): os.remove(tmp)
        raise
