import asyncio
from functools import wraps

def resourced_retry(sem: asyncio.Semaphore):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(3):
                try:
                    async with sem:
                        return await func(*args, **kwargs)
                except Exception:
                    if attempt == 2: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def memory_safe_stream(iterable):
    for item in iterable:
        yield item
        await asyncio.sleep(0)
