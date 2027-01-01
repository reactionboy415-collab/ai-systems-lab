import asyncio
from typing import AsyncGenerator, Iterable

async def stream_with_retry(items: Iterable, limit: int) -> AsyncGenerator:
    sem = asyncio.Semaphore(limit)
    for item in items:
        for attempt in range(3):
            async with sem:
                try:
                    # Simulate I/O work with resource constraints
                    await asyncio.sleep(0.05)
                    yield f"Processed: {item}"
                    break
                except Exception:
                    if attempt == 2: raise
                    await asyncio.sleep(0.2)

# Example usage: async for res in stream_with_retry(range(10), 3): print(res)
