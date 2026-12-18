import asyncio
from functools import wraps

def async_retry(retries: int = 3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == retries - 1: raise e
        return wrapper
    return decorator

async def bounded_stream(items: list, limit: int):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem: yield item
