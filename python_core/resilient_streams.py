import asyncio
from functools import wraps

def retry(n=3):
    def dec(f):
        @wraps(f)
        async def w(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception:
                    if i == n - 1: raise
                    await asyncio.sleep(0.1)
        return w
    return dec

async def bounded_gen(items, limit=5):
    sem = asyncio.Semaphore(limit)
    @retry(n=3)
    async def op(x):
        async with sem: return x * 2
    for item in items: yield await op(item)
