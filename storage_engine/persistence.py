import sqlite3, json, os, tempfile, time

def setup_sqlite(path):
    conn = sqlite3.connect(path)
    conn.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
    return conn

def atomic_json_dump(path, data):
    tmp_fd, tmp_path = tempfile.mkstemp(dir=os.path.dirname(path))
    with os.fdopen(tmp_fd, 'w') as f:
        json.dump(data, f)
    os.replace(tmp_path, path)

def prune_cache(cache_dir, ttl=600):
    now = time.time()
    for entry in os.scandir(cache_dir):
        if entry.stat().st_mtime < (now - ttl):
            os.remove(entry.path)
