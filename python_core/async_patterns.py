import asyncio, functools
from collections.abc import AsyncGenerator

def async_retry(retries: int = 3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception: 
                    if i == retries - 1: raise
                    await asyncio.sleep(0.1 * (2 ** i))
        return wrapper
    return decorator

async def bounded_stream(tasks, limit: int = 5) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    for t in tasks:
        async with sem: yield await t

# Usage: async for x in bounded_stream([async_retry()(job)(i) for i in range(50)]): print(x)
