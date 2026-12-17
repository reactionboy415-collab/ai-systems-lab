import os, json, fcntl, sqlite3

def optimize_db(path):
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
    return conn

def atomic_save(path, data):
    tmp = f"{path}.tmp"
    with open(tmp, 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f)
        f.flush()
        os.fsync(f.fileno())
    os.rename(tmp, path)

def lru_evict(cache, limit):
    while len(cache) > limit:
        cache.pop(next(iter(cache)))
