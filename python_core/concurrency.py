import asyncio, functools
from typing import AsyncGenerator, TypeVar, Callable

T = TypeVar("T")

def retry(attempts: int = 3):
    def decorator(func: Callable):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception: 
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def bounded_stream(sem: asyncio.Semaphore, data: list[T]) -> AsyncGenerator[T, None]:
    async with sem:
        for item in data:
            yield item  # Memory-safe iteration within semaphore scope
