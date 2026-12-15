import asyncio, functools
from typing import AsyncGenerator, List

def retry(attempts: int = 3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def safe_stream(data: List, size: int) -> AsyncGenerator:
    for i in range(0, len(data), size): yield data[i : i + size]

sem = asyncio.Semaphore(5)
@retry(2)
async def gated_call(c): async with sem: return sum(c)
