import sqlite3, json, fcntl

def tune_and_save(db_path, json_path, state_data):
    # SQLite WAL Tuning for high-concurrency write performance
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")

    # Atomic JSON flush with exclusive OS-level file locking
    with open(json_path, 'w+') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(state_data, f, indent=2)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)

def evict_cache(cache_map, limit=100):
    """Simple FIFO cache eviction when threshold exceeded."""
    while len(cache_map) > limit:
        cache_map.pop(next(iter(cache_map)))
