import asyncio
from functools import wraps

def retry(n=3):
    def dec(f):
        @wraps(f)
        async def wrp(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception:
                    if i == n - 1: raise
                    await asyncio.sleep(0.1 * (i + 1))
        return wrp
    return dec

async def memory_safe_gen(src, limit=10):
    sem = asyncio.Semaphore(limit)
    for item in src:
        async with sem: yield item
