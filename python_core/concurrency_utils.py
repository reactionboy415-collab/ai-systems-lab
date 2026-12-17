import asyncio
from functools import wraps

def retry(attempts=3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
                    await asyncio.sleep(0.1 * (2 ** i))
        return wrapper
    return decorator

async def bounded_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield await asyncio.sleep(0, result=item)
