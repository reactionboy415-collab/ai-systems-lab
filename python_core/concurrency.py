import asyncio
from functools import wraps

def retry(times=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*a, **kw):
            for i in range(times):
                try: return await f(*a, **kw)
                except Exception: 
                    if i == times - 1: raise
        return wrapper
    return decorator

async def safe_batch_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    async def task(x):
        async with sem: return await asyncio.sleep(0, x)
    for i in range(0, len(items), limit):
        yield await asyncio.gather(*[task(x) for x in items[i:i+limit]])
