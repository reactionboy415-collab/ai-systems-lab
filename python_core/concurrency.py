import asyncio
from functools import wraps

def retry_async(attempts: int):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
        return wrapper
    return decorator

async def safe_stream(data, limit: int):
    sem = asyncio.Semaphore(limit)
    for item in data:
        async with sem: yield await retry_async(2)(asyncio.sleep)(0) or item
