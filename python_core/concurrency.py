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
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator
async def safe_gen(items, limit=5):
    sem = asyncio.Semaphore(limit)
    async def work(x): return x
    for item in items:
        async with sem: yield await retry()(work)(item)
