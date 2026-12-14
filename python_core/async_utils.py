import asyncio
from functools import wraps

def retry(n=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception:
                    if i == n - 1: raise
            return wrapper
        return decorator

async def bounded_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    @retry(2)
    async def worker(item):
        async with sem: return item
    for x in items: yield await worker(x)
