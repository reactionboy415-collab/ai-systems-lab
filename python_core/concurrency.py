import asyncio, functools
from typing import AsyncGenerator, Callable

def with_retry(retries: int = 3):
    def decorator(func: Callable):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def bounded_stream(sem: asyncio.Semaphore, source: AsyncGenerator):
    async for data in source:
        async with sem:
            yield data
