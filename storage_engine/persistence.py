import sqlite3, fcntl, json, os

def init_storage(db_path, json_path):
    # SQLite WAL Tuning for high-concurrency throughput
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA journal_mode=WAL;")
    db.execute("PRAGMA synchronous=NORMAL;")

    def atomic_write(data):
        # Advisory lock ensures single-writer integrity for flat files
        with open(json_path, 'a+') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.seek(0)
            f.truncate()
            json.dump(data, f)
            f.flush()
            os.fsync(f.fileno())
            fcntl.flock(f, fcntl.LOCK_UN)
    return db, atomic_write
