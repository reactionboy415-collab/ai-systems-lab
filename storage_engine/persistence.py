import sqlite3, os, json, tempfile

class Engine:
    def __init__(self, db_path):
        self.db = sqlite3.connect(db_path)
        self.db.execute("PRAGMA journal_mode=WAL;")
        self.db.execute("PRAGMA synchronous=NORMAL;")

    def save_atomic(self, path, payload):
        with tempfile.NamedTemporaryFile('w', dir=os.path.dirname(path), delete=False) as f:
            json.dump(payload, f)
            tmp_path = f.name
        os.replace(tmp_path, path)

    def prune(self, limit):
        self.db.execute("DELETE FROM cache WHERE id NOT IN (SELECT id FROM cache ORDER BY ts DESC LIMIT ?)", (limit,))
        self.db.commit()
