import asyncio
from functools import wraps

def retry(times: int = 3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(times):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == times - 1: raise
        return wrapper
    return decorator

async def bounded_stream(items: list, limit: int):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield item
