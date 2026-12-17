import asyncio
from typing import AsyncGenerator, Any, Callable

async def throttled_generator(items: list, func: Callable, limit: int = 5) -> AsyncGenerator[Any, None]:
    sem = asyncio.Semaphore(limit)

    async def _execute(item: Any) -> Any:
        async with sem:
            for i in range(3):
                try:
                    return await func(item)
                except Exception:
                    if i == 2: raise
                    await asyncio.sleep(0.1 * (i + 1))

    tasks = [_execute(i) for i in items]
    for future in asyncio.as_completed(tasks):
        yield await future
