import asyncio
from typing import AsyncGenerator

def retry_async(n: int):
    def decorator(f):
        async def wrapper(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except: (i == n - 1) and exec("raise")
        return wrapper
    return decorator

async def safe_stream(items: list, limit: int) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield await asyncio.sleep(0.01, item)

if __name__ == "__main__":
    asyncio.run(safe_stream(range(10), 3).__anext__())
