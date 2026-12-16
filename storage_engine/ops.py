import fcntl, sqlite3, contextlib

@contextlib.contextmanager
def atomic_write(path):
    with open(path, 'r+') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try: yield f
        finally: fcntl.flock(f, fcntl.LOCK_UN)

def tune_sqlite(conn: sqlite3.Connection):
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA cache_size=-64000;")

def evict_oldest(cache: dict, limit: int):
    while len(cache) > limit:
        cache.pop(next(iter(cache)))
