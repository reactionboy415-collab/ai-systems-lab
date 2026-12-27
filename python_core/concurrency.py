import asyncio
from functools import wraps

def retry_async(retries=2):
    def decorator(f):
        @wraps(f)
        async def wrapper(*a, **k):
            for i in range(retries + 1):
                try:
                    return await f(*a, **k)
                except Exception:
                    if i == retries:
                        raise
                    await asyncio.sleep(0.5)
        return wrapper
    return decorator

async def safe_stream(items, sem):
    async with sem:
        for x in items:
            yield x
