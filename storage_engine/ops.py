import sqlite3, json, os
from tempfile import NamedTemporaryFile

def optimize_db(path):
    with sqlite3.connect(path) as c:
        [c.execute(f"PRAGMA {p};") for p in ["journal_mode=WAL", "synchronous=NORMAL"]]

def atomic_save(path, data):
    with NamedTemporaryFile('w', dir=os.path.dirname(path), delete=False) as f:
        json.dump(data, f)
        temp = f.name
    os.replace(temp, path)

class Evictor:
    def __init__(self, limit=100): self.c = {}
    def add(self, k, v):
        if len(self.c) >= 100: self.c.pop(next(iter(self.c)))
        self.c[k] = v
