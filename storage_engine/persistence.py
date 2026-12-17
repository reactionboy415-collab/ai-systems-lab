import sqlite3, os, json, tempfile

def configure_engine(db_path, data_path, payload):
    # SQLite WAL tuning for high-concurrency performance
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")

    # Atomic flat-file persistence via tempfile swap
    dir_name = os.path.dirname(data_path)
    fd, tmp = tempfile.mkstemp(dir=dir_name)
    with os.fdopen(fd, 'w') as f:
        json.dump(payload, f)
    os.replace(tmp, data_path)

def lru_evict(cache, limit=128):
    """Simple FIFO-based eviction to manage memory footprint."""
    while len(cache) > limit:
        cache.pop(next(iter(cache)))
