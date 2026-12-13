import sqlite3, json, os

def configure_sqlite(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn

def atomic_json_save(path, data):
    temp = f"{path}.tmp"
    with open(temp, "w") as f:
        json.dump(data, f)
    os.replace(temp, path)

def evict_lru(cache, max_size):
    if len(cache) > max_size:
        key = next(iter(cache))
        del cache[key]

# Usage: db = configure_sqlite('app.db'); atomic_json_save('meta.json', {})
