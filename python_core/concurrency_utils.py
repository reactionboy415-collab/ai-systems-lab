import asyncio
from typing import AsyncGenerator, Callable

def async_retry(retries: int = 3):
    def decorator(f: Callable):
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def bounded_stream(items: list, limit: int) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield await asyncio.sleep(0, result=item)
