import asyncio, functools
from typing import AsyncGenerator, Callable

def safe_retry_stream(sem: asyncio.Semaphore, limit: int = 3):
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs) -> AsyncGenerator:
            async with sem:
                for attempt in range(limit):
                    try:
                        async for item in func(*args, **kwargs):
                            yield item
                        break
                    except Exception as e:
                        if attempt == limit - 1: raise e
                        await asyncio.sleep(2 ** attempt)
        return wrapper
    return decorator
