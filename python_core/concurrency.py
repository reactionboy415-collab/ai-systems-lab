import asyncio
from functools import wraps

def retry(attempts=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
        return wrapper
    return decorator

async def bounded_generator(data, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in data:
        async with sem:
            yield item
