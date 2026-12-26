import os, json, tempfile, sqlite3

def atomic_save(path, data):
    """Atomic JSON write via temporary file swap to ensure consistency."""
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path))
    try:
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f)
        os.replace(tmp, path)
    except Exception:
        if os.path.exists(tmp): os.remove(tmp)
        raise

def optimize_db(conn):
    """Enable WAL mode and set 2MB cache limit for efficient eviction."""
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA cache_size=-2000")
