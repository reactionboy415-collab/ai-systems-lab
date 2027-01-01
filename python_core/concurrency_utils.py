import asyncio, functools
from typing import AsyncGenerator, Any

def async_retry(retries: int = 3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception: 
                    if i == retries - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def throttled_stream(sem: asyncio.Semaphore, items: list) -> AsyncGenerator[Any, None]:
    for item in items:
        async with sem:
            yield await async_retry()(asyncio.sleep)(0.01, result=item)
