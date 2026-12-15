import asyncio
from typing import AsyncIterable, Any
def retry_async(attempts: int = 3):
    def decorator(func):
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
        return wrapper
    return decorator
async def safe_batch_process(items: list, limit: int, task) -> AsyncIterable[Any]:
    sem = asyncio.Semaphore(limit)
    async def sem_task(item):
        async with sem: return await retry_async()(task)(item)
    for i in range(0, len(items), limit):
        yield await asyncio.gather(*(sem_task(x) for x in items[i:i+limit]))
