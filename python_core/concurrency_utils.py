import asyncio
from functools import wraps

def retry_async(attempts=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
                    await asyncio.sleep(0.1 * (2 ** i))
        return wrapper
    return decorator

async def safe_chunked_stream(sem: asyncio.Semaphore, items: list, size: int):
    async with sem:
        for i in range(0, len(items), size):
            yield items[i : i + size]
