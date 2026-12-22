import asyncio, functools
from typing import AsyncGenerator, Iterable, Any

def async_retry(retries: int = 3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await f(*args, **kwargs)
                except Exception: 
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def safe_stream(data: Iterable[Any], limit: int) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    for item in data:
        async with sem:
            yield item
