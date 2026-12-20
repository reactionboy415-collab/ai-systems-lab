import asyncio
from typing import AsyncGenerator, List, Callable

def async_retry(retries: int = 3):
    def decorator(func: Callable):
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def semaphore_stream(items: List[int], sem: asyncio.Semaphore) -> AsyncGenerator[int, None]:
    async with sem:
        for item in items:
            yield item * 2 # Process items within concurrency bounds
