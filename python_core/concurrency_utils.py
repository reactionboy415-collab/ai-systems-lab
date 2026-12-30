import asyncio
from functools import wraps

def throttled_retry(sem: asyncio.Semaphore, limit: int = 3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            async with sem:
                for i in range(limit):
                    try: return await func(*args, **kwargs)
                    except Exception:
                        if i == limit - 1: raise
                        await asyncio.sleep(1.5**i)
        return wrapper
    return decorator

async def safe_stream(iterator):
    for item in iterator:
        yield item
        await asyncio.sleep(0)
