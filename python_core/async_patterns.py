import asyncio
from functools import wraps

def retry_async(f):
    @wraps(f)
    async def wrapper(*args, **kwargs):
        for i in range(3):
            try: return await f(*args, **kwargs)
            except Exception:
                if i == 2: raise
                await asyncio.sleep(0.1)
    return wrapper

async def bounded_stream(iterator, limit=10):
    sem = asyncio.Semaphore(limit)
    for item in iterator:
        async with sem:
            yield item
