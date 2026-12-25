import json, os, sqlite3
from tempfile import NamedTemporaryFile

class AtomicStore:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path, isolation_level=None)
        self.conn.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

    def safe_json_write(self, path, data):
        with NamedTemporaryFile('w', dir=os.path.dirname(path), delete=False) as f:
            json.dump(data, f)
            tmp = f.name
        os.replace(tmp, path)

    def lru_evict(self, cache, max_size):
        while len(cache) > max_size:
            cache.pop(next(iter(cache)))
