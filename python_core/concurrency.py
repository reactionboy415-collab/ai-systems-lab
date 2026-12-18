import asyncio, functools
from typing import AsyncGenerator, Any

def throttled_retry(limit: int):
    sem = asyncio.Semaphore(limit)
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            async with sem:
                for i in range(3):
                    try: return await func(*args, **kwargs)
                    except Exception:
                        if i == 2: raise
                        await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def lazy_stream(items: list) -> AsyncGenerator[Any, None]:
    for item in items: yield item
