import os, tempfile, sqlite3

def atomic_save(path: str, data: str):
    """Ensures atomic file updates via filesystem rename."""
    dir_name = os.path.dirname(path)
    with tempfile.NamedTemporaryFile('w', dir=dir_name, delete=False) as tf:
        tf.write(data)
        temp_name = tf.name
    os.replace(temp_name, path)

def optimize_db(conn: sqlite3.Connection):
    """Applies WAL mode and tunes cache for performance."""
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA cache_size=-64000;")  # 64MB LRU cache
    conn.commit()
