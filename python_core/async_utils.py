import asyncio
from functools import wraps

def retry(n):
    def dec(f):
        @wraps(f)
        async def wrap(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except:
                    if i == n - 1: raise
        return wrap
    return dec

async def safe_gen(items, limit=5):
    sem = asyncio.Semaphore(limit)
    @retry(3)
    async def worker(x):
        async with sem: return x
    for i in items: yield await worker(i)
