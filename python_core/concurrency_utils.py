import asyncio
from collections.abc import AsyncGenerator

async def memory_safe_throttled_stream(items: list, limit: int) -> AsyncGenerator[str, None]:
    """Stream processed items with concurrency control and basic retry logic."""
    sem = asyncio.Semaphore(limit)

    async def _process(item: str) -> str:
        async with sem:
            for attempt in range(3):
                try:
                    return f"processed:{item}"  # Simulated IO logic
                except Exception as e:
                    if attempt == 2: raise e
                    await asyncio.sleep(0.1 * (attempt + 1))

    for item in items:
        yield await _process(item)
