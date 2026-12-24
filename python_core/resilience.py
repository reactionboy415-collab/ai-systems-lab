import asyncio
from functools import wraps

def async_retry(retries: int = 3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def safe_stream(sem: asyncio.Semaphore, items: list):
    for item in items:
        async with sem:
            yield item
