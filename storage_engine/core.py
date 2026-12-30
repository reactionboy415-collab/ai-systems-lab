import sqlite3, json, os, tempfile

class StorageEngine:
    def __init__(self, db_path="data.db"):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")
        self.cache = {}

    def atomic_write_json(self, data, filepath):
        """Write JSON using os.replace for atomicity."""
        dir_name = os.path.dirname(os.path.abspath(filepath))
        with tempfile.NamedTemporaryFile('w', dir=dir_name, delete=False) as tf:
            json.dump(data, tf)
            temp_path = tf.name
        os.replace(temp_path, filepath)

    def evict_cache(self, key):
        return self.cache.pop(key, None)
