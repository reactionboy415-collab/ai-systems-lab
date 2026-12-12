import asyncio
from typing import AsyncGenerator, Callable, Any

async def throttled_stream(func: Callable, items: list, limit: int = 3) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    async def _execute(item: Any):
        async with sem:
            for attempt in range(3):
                try:
                    return await func(item)
                except Exception:
                    if attempt == 2: raise
                    await asyncio.sleep(0.1)

    tasks = [asyncio.create_task(_execute(i)) for i in items]
    for future in asyncio.as_completed(tasks):
        yield await future
