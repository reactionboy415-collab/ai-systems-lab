import sqlite3, fcntl, json, collections

def init_engine(db_path, json_path, max_cache=100):
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")
    cache = collections.OrderedDict()

    def atomic_persist(key, data):
        # Simple LRU cache eviction
        if len(cache) >= max_cache: cache.popitem(last=False)
        cache[key] = data
        with open(json_path, 'w+') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(list(cache.items()), f)
            f.flush()
            fcntl.flock(f, fcntl.LOCK_UN)

    return db, atomic_persist
