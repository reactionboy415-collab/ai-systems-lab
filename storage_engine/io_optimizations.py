import sqlite3, fcntl, json
from pathlib import Path

def tune_sqlite(conn: sqlite3.Connection):
    """Optimizes SQLite for high-concurrency WAL mode."""
    conn.executescript("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;")

def atomic_write(path: Path, data: dict, max_size: int = 100):
    """Writes JSON with flock and basic FIFO eviction."""
    with open(path, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        # Eviction: maintain max_size entries
        trimmed = dict(list(data.items())[-max_size:])
        f.truncate()
        json.dump(trimmed, f)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)
