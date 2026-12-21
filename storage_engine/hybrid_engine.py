import os, json, sqlite3, tempfile
from collections import OrderedDict

class StorageManager:
    def __init__(self, db_path, cache_limit=100):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = OrderedDict()
        self.cache_limit = cache_limit

    def save_atomic_json(self, path, data):
        with tempfile.NamedTemporaryFile('w', dir=os.path.dirname(path), delete=False) as f:
            json.dump(data, f)
            f_path = f.name
        os.replace(f_path, path)

    def fetch_with_eviction(self, key, fetcher):
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        res = fetcher(key)
        if len(self.cache) >= self.cache_limit: self.cache.popitem(last=False)
        self.cache[key] = res
        return res
