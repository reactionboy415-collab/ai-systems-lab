import asyncio
from functools import wraps

def async_retry(retries: int = 3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def sem_stream(data: list, limit: int):
    sem = asyncio.Semaphore(limit)
    for item in data:
        async with sem:
            yield item  # Memory-safe backpressure-aware yield
