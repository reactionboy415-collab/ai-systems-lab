import json, os, sqlite3
from tempfile import NamedTemporaryFile

def init_storage(db_path, cache_path, cache_map):
    # SQLite WAL tuning for high concurrency
    con = sqlite3.connect(db_path)
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute("PRAGMA synchronous=NORMAL;")

    # Atomic JSON swap to prevent partial writes
    tmp_dir = os.path.dirname(cache_path)
    with NamedTemporaryFile('w', dir=tmp_dir, delete=False) as f:
        json.dump(cache_map, f)
        temp_name = f.name
    os.replace(temp_name, cache_path)

    # Simple LRU-style eviction: prune oldest key if over limit
    if len(cache_map) > 500: 
        cache_map.pop(next(iter(cache_map)))
