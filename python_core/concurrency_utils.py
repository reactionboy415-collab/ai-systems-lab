import asyncio
from functools import wraps

def retry(times):
    def decorator(f):
        @wraps(f)
        async def wrapper(*a, **k):
            for i in range(times):
                try: return await f(*a, **k)
                except Exception:
                    if i == times - 1: raise
        return wrapper
    return decorator

async def safe_stream(data, limit):
    sem = asyncio.Semaphore(limit)
    @retry(3)
    async def worker(x):
        async with sem: return x
    for item in data: yield await worker(item)
