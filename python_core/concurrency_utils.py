import asyncio
from functools import wraps

def with_retry(attempts=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def throttled_map(func, items, limit=5):
    sem = asyncio.Semaphore(limit)
    async def worker(item):
        async with sem: return await func(item)
    return await asyncio.gather(*(worker(i) for i in items))
