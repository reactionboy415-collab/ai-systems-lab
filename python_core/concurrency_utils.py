import asyncio
from typing import AsyncIterable, Any

async def throttled_generator(stream: AsyncIterable[Any], semaphore: asyncio.Semaphore):
    """Processes an async stream with backpressure and retry-on-failure logic."""
    async for item in stream:
        async with semaphore:
            for attempt in range(3):
                try:
                    # Business logic placeholder for processing item
                    yield item
                    break
                except Exception:
                    if attempt == 2: raise
                    await asyncio.sleep(0.1 * (2 ** attempt))

# Usage: async for data in throttled_generator(raw_stream, asyncio.Semaphore(10)):
