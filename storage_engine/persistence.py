import sqlite3, os, json

def init_engine(db_path, cache_kb=2000):
    conn = sqlite3.connect(db_path)
    # SQLite WAL tuning for high-concurrency performance
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute(f"PRAGMA cache_size=-{cache_kb};")
    return conn

def atomic_save(path, data):
    """Atomic JSON persistence using os.replace (POSIX-compliant)."""
    tmp = f"{path}.tmp"
    with open(tmp, 'w') as f:
        json.dump(data, f)
    os.replace(tmp, path)

# Usage: db = init_engine('meta.db'); atomic_save('config.json', {'id': 1})
