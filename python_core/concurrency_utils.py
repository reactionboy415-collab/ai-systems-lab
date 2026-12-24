import asyncio, functools
from typing import AsyncGenerator

_sem = asyncio.Semaphore(10)

def async_retry_limit(retries: int = 3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(retries):
                try:
                    async with _sem:
                        return await func(*args, **kwargs)
                except Exception as e:
                    if attempt == retries - 1: raise e
        return wrapper
    return decorator

async def memory_safe_stream(source_list: list) -> AsyncGenerator:
    for item in source_list:
        yield item
