import asyncio
from functools import wraps

def retry(n=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(n):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == n - 1: raise
        return wrapper
    return decorator

async def sem_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    async def worker(i):
        async with sem: return i
    for t in asyncio.as_completed([worker(x) for x in items]):
        yield await t
