import asyncio
from functools import wraps

def retry(times: int):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(times):
                try:
                    return await f(*args, **kwargs)
                except Exception:
                    if i == times - 1: raise
        return wrapper
    return decorator

async def memory_safe_batch(source, limit: int):
    sem = asyncio.Semaphore(limit)
    async for item in source:
        async with sem:
            yield item
