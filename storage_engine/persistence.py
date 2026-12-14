import json, fcntl, sqlite3

def init_engine(db_path, json_path):
    # SQLite WAL tuning for high-concurrency throughput
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    def atomic_write(data):
        with open(json_path, 'r+') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.seek(0); f.truncate()
            json.dump(data, f)
            f.flush(); fcntl.flock(f, fcntl.LOCK_UN)

    # Basic manual cache eviction logic (LRU style)
    evict = lambda cache, limit: {k: cache[k] for k in list(cache)[-limit:]}
    return db, atomic_write, evict
