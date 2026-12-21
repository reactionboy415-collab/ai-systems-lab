import sqlite3, json, os

class Engine:
    def __init__(self, path):
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    def atomic_json_save(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            json.dump(data, f)
        os.replace(tmp, path)

    def cache_set(self, cache, key, val, limit=500):
        if len(cache) >= limit:
            cache.pop(next(iter(cache)))
        cache[key] = val
        self.atomic_json_save(f"data/{key}.json", val)
