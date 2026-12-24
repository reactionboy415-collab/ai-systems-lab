import asyncio
from typing import AsyncGenerator, Iterable, Any

async def memory_safe_processor(items: Iterable[Any], limit: int) -> AsyncGenerator[Any, None]:
    """Limits concurrency via Semaphore and streams results to save memory."""
    sem = asyncio.Semaphore(limit)

    async def _safe_run(item: Any, retries: int = 2) -> Any:
        async with sem:
            for attempt in range(retries + 1):
                try:
                    return await asyncio.to_thread(lambda: item * 2)
                except Exception as e:
                    if attempt == retries: raise e
                    await asyncio.sleep(0.1)

    tasks = [_safe_run(i) for i in items]
    for task in asyncio.as_completed(tasks):
        yield await task
