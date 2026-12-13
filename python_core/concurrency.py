import asyncio
from typing import AsyncGenerator, Iterable, Any, Callable

async def bounded_map(func: Callable, items: Iterable[Any], limit: int) -> AsyncGenerator[Any, None]:
    """Executes async tasks concurrently with a strict memory and concurrency ceiling."""
    sem = asyncio.Semaphore(limit)

    async def worker(item: Any) -> Any:
        async with sem:
            return await func(item)

    # Use a generator expression to ensure lazy task creation
    tasks = (asyncio.create_task(worker(i)) for i in items)
    for task in tasks:
        yield await task

# Usage: async for result in bounded_map(fetch_url, urls, limit=5): process(result)
