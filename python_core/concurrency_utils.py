import asyncio
from functools import wraps

def async_retry(attempts=3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def throttled_gen(items, limit):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem: yield item
