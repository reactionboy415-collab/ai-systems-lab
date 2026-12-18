import asyncio
from typing import AsyncGenerator, Iterable, Callable

async def bounded_retry_gen(items: Iterable, task: Callable, limit: int = 5) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    async def worker(item):
        async with sem:
            for attempt in range(3):
                try:
                    return await task(item)
                except Exception:
                    if attempt == 2: raise
                    await asyncio.sleep(0.1)

    tasks = [asyncio.create_task(worker(i)) for i in items]
    for fut in asyncio.as_completed(tasks):
        yield await fut
