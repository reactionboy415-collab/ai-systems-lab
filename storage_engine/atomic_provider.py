import sqlite3, json, os

class AtomicStorage:
    def __init__(self, dsn=":memory:"):
        self.conn = sqlite3.connect(dsn)
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA synchronous=NORMAL;")

    def commit_json(self, path, payload, cache_ref=None):
        """Atomically write JSON and evict cache entry."""
        tmp = f"{path}.{os.getpid()}.tmp"
        try:
            with open(tmp, 'w') as f:
                json.dump(payload, f)
            os.replace(tmp, path)
            if cache_ref is not None: cache_ref.pop(path, None)
        finally:
            if os.path.exists(tmp): os.remove(tmp)
