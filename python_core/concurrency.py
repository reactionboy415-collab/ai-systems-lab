import asyncio
from functools import wraps
from typing import AsyncGenerator

def retry(times: int):
    def decorator(f):
        @wraps(f)
        async def wrapper(*a, **kw):
            for i in range(times):
                try: return await f(*a, **kw)
                except Exception:
                    if i == times - 1: raise
        return wrapper
    return decorator
async def stream_safe(items: list, limit: int) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    for x in items:
        async with sem: yield x
