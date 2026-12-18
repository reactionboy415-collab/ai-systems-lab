import sqlite3, json, os

def setup_engine(db_path, cache_path):
    # SQLite WAL tuning for high-concurrency environments
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")

    # Atomic write pattern with basic cache eviction
    def persist_cache(cache, max_size=100):
        if len(cache) > max_size:
            cache.pop(next(iter(cache)))  # Basic FIFO eviction
        
        temp_file = f"{cache_path}.tmp"
        with open(temp_file, 'w') as f:
            json.dump(cache, f)
        os.replace(temp_file, cache_path)  # Atomic rename swap

    return conn, persist_cache
