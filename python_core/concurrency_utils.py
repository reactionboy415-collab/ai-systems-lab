import asyncio
from functools import wraps

def retry_task(retries=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*a, **kw):
            for i in range(retries):
                try: return await f(*a, **kw)
                except Exception:
                    if i == retries - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def memory_safe_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    async def worker(item):
        async with sem: return await retry_task()(lambda: item)()
    for coro in asyncio.as_completed([worker(i) for i in items]):
        yield await coro
