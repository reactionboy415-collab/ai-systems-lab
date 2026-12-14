import asyncio
from typing import AsyncIterable, Any

async def memory_safe_retry_pool(items: list, limit: int = 3) -> AsyncIterable[Any]:
    """Throttles execution with a semaphore and provides memory-safe chunking."""
    sem = asyncio.Semaphore(limit)

    async def _worker(item: Any):
        async with sem:
            for _ in range(3):  # Simple retry loop
                try: return await asyncio.wait_for(asyncio.sleep(0.01, item), 1.0)
                except Exception: continue
            raise Exception(f"Task failed: {item}")

    for i in range(0, len(items), limit):
        batch = items[i:i + limit]
        yield await asyncio.gather(*(_worker(x) for x in batch))
