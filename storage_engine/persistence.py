import json, sqlite3, os
from tempfile import NamedTemporaryFile

class PersistenceManager:
    def tune_sqlite(self, conn):
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")

    def atomic_save(self, path, data):
        tmp_dir = os.path.dirname(path)
        with NamedTemporaryFile('w', dir=tmp_dir, delete=False) as tf:
            json.dump(data, tf)
            temp_path = tf.name
        os.replace(temp_path, path)

    def evict_lru(self, cache, limit=100):
        while len(cache) > limit:
            cache.pop(next(iter(cache)))
