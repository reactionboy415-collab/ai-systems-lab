import json, os, sqlite3, tempfile

def atomic_json_write(path, data):
    tmp_dir = os.path.dirname(path)
    with tempfile.NamedTemporaryFile('w', dir=tmp_dir, delete=False) as f:
        json.dump(data, f)
        f.flush(); os.fsync(f.fileno())
        tmp_path = f.name
    os.replace(tmp_path, path)

def setup_sqlite(db_path):
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")
    return db

def apply_eviction(cache, limit):
    while len(cache) > limit: 
        cache.pop(next(iter(cache)))
