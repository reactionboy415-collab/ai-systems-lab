import asyncio
from functools import wraps

def retry(retries=3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*a, **k):
            for i in range(retries):
                try: return await f(*a, **k)
                except Exception: 
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def limited_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem: yield item
