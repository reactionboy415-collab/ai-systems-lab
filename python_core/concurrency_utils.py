import asyncio
from functools import wraps

def async_retry(attempts=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def safe_generator(items, semaphore):
    async with semaphore:
        for item in items: yield item; await asyncio.sleep(0)
