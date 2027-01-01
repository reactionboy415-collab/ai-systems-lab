import json, os, sqlite3
from tempfile import NamedTemporaryFile

def atomic_save(path, data):
    with NamedTemporaryFile('w', dir=os.path.dirname(path), delete=False) as f:
        json.dump(data, f); os.fsync(f.fileno())
    os.replace(f.name, path)

def tune_db(conn):
    conn.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

class VolatileCache:
    def __init__(self, size=100):
        self.data = {}
        self.size = size
    def push(self, k, v):
        if len(self.data) >= self.size: self.data.pop(next(iter(self.data)))
        self.data[k] = v
