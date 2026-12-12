import os, json, sqlite3

def atomic_json_write(path, data):
    temp_file = f"{path}.tmp"
    with open(temp_file, 'w') as f:
        json.dump(data, f)
    os.replace(temp_file, path)

def optimize_sqlite(db_conn):
    db_conn.execute("PRAGMA journal_mode=WAL;")
    db_conn.execute("PRAGMA synchronous=NORMAL;")
    db_conn.execute("PRAGMA cache_size=-64000;")

def evict_lru(cache, limit=100):
    while len(cache) > limit:
        cache.pop(next(iter(cache)))

# Usage: atomic_json_write('conf.json', {'v': 1})
