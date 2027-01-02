import json, os, sqlite3, collections

class Engine:
    def __init__(self, db_path, cache_size=100):
        self.conn = sqlite3.connect(db_path)
        self.conn.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = collections.OrderedDict()
        self.cache_limit = cache_size

    def atomic_save(self, path, data):
        tmp = f"{path}.tmp"
        with open(tmp, 'w') as f:
            json.dump(data, f)
        os.replace(tmp, path)
        self.cache[path] = data
        if len(self.cache) > self.cache_limit:
            self.cache.popitem(last=False)

    def close(self): self.conn.close()
