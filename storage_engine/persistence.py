import sqlite3, json, fcntl, time

def setup_storage(db_path, json_path):
    # SQLite WAL tuning and file-system atomicity
    db = sqlite3.connect(db_path)
    db.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
    def atomic_write(data):
        with open(json_path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            fcntl.flock(f, fcntl.LOCK_UN)

    def evict_cache(cache, ttl_sec):
        now = time.time()
        return {k: v for k, v in cache.items() if now - v['t'] < ttl_sec}

    return db, atomic_write, evict_cache
