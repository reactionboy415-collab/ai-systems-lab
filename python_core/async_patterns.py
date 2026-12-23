import asyncio
from typing import AsyncGenerator, Iterable

async def safe_throttled_stream(items: Iterable[int], limit: int) -> AsyncGenerator[int, None]:
    sem = asyncio.Semaphore(limit)

    async def worker(val: int, retries: int = 3) -> int:
        async with sem:
            for attempt in range(retries):
                try:
                    await asyncio.sleep(0.01)  # Simulated I/O
                    return val * 2
                except Exception:
                    if attempt == retries - 1: raise
                    await asyncio.sleep(2 ** attempt)

    tasks = (worker(i) for i in items)
    for coro in asyncio.as_completed(tasks):
        yield await coro
