import asyncio
from typing import AsyncGenerator, Iterable, Any

async def bounded_stream(items: Iterable[Any], limit: int) -> AsyncGenerator[Any, None]:
    """Yields processed items with a semaphore to prevent memory exhaustion."""
    sem = asyncio.Semaphore(limit)

    async def process(item: Any) -> Any:
        async with sem:
            await asyncio.sleep(0.05)  # Simulate non-blocking I/O
            return f"processed_{item}"

    for item in items:
        yield await process(item)

# Usage: async for res in bounded_stream(range(100), 5): print(res)
