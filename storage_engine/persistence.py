import json, os, sqlite3

def atomic_write_json(path, data):
    tmp = f"{path}.tmp"
    with open(tmp, 'w') as f: json.dump(data, f)
    os.replace(tmp, path)

def tune_sqlite(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA cache_size=-64000")
    return conn

class Cache(dict):
    def add(self, key, val, cap=100):
        if len(self) >= cap:
            self.pop(next(iter(self)))
        self[key] = val
