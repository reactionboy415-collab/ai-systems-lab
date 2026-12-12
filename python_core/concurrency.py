import asyncio
from typing import AsyncGenerator, TypeVar, Callable

T = TypeVar("T")
limit = asyncio.Semaphore(5)

async def stream_safe(items: list[T], task: Callable) -> AsyncGenerator[T, None]:
    """Memory-efficient throttled generator with retry capability."""
    for item in items:
        async with limit:
            for attempt in range(3):
                try:
                    yield await task(item)
                    break
                except Exception:
                    if attempt == 2: raise
                    await asyncio.sleep(0.1)
