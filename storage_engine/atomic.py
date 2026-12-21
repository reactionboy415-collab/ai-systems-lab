import os, sqlite3, json

def setup_engine(db_path, json_path, data):
    # SQLite WAL tuning for high concurrency
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    # Atomic JSON write: write to tmp then swap (prevents partial writes)
    tmp_path = f"{json_path}.tmp"
    with open(tmp_path, 'w') as f:
        json.dump(data, f)
    os.replace(tmp_path, json_path)

    # Basic Cache Eviction: clear shared buffers to force reload
    conn.execute("PRAGMA shrink_memory;")
    return conn
