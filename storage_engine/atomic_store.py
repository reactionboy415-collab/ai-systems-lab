import sqlite3, os, json, tempfile

def init_engine(db_path, json_path, cache):
    # SQLite WAL Tuning for high-concurrency performance
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    # Atomic Flat-file JSON Write via tempfile rename
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(json_path))
    with os.fdopen(fd, 'w') as f:
        json.dump(cache, f)
    os.replace(tmp, json_path)
    # Simple FIFO cache eviction policy
    if len(cache) > 500:
        cache.pop(next(iter(cache)))
    return conn, cache
