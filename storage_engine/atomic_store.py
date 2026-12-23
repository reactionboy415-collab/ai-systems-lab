import json, sqlite3, os
from tempfile import NamedTemporaryFile

def save_json_atomic(path, data):
    with NamedTemporaryFile('w', dir=os.path.dirname(path), delete=False) as f:
        json.dump(data, f)
        os.fsync(f.fileno())
        temp_path = f.name
    os.replace(temp_path, path)

def setup_sqlite(db_path):
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")
    return db

def evict_cache(db, limit=1000):
    query = "DELETE FROM cache WHERE id NOT IN (SELECT id FROM cache ORDER BY access_ts DESC LIMIT ?)"
    db.execute(query, (limit,))
    db.commit()
