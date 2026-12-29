import asyncio
from functools import wraps

def retry(attempts: int = 3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def stream_bounded(items, limit: int):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield item
