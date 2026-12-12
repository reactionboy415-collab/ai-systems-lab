import sqlite3, fcntl, json, os
from collections import OrderedDict

class StorageEngine:
    def __init__(self, db_path, json_path):
        self.db = sqlite3.connect(db_path, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")
        self.cache = OrderedDict()
        self.json_path = json_path

    def persist_atomic(self, data):
        with open(self.json_path, 'w') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(data, f)
            os.fsync(f.fileno())
            fcntl.flock(f, fcntl.LOCK_UN)
        while len(self.cache) > 100:
            self.cache.popitem(last=False)
