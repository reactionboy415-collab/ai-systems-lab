import sqlite3, json, fcntl, time

def init_storage(db_path):
    conn = sqlite3.connect(db_path)
    conn.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
    return conn

def atomic_json_save(path, data):
    with open(path, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)

def apply_eviction(cache, ttl):
    now = time.time()
    expired = [k for k, v in cache.items() if now - v['ts'] > ttl]
    for k in expired: del cache[k]
