import asyncio, functools
from typing import AsyncIterable, Any, Callable
def retry(times: int):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **kw):
            for i in range(times):
                try: return await f(*a, **kw)
                except Exception:
                    if i == times - 1: raise
                    await asyncio.sleep(0.5)
            return wrapper
        return decorator

async def throttled_gen(items: list, limit: int, op: Callable) -> AsyncIterable[Any]:
    sem = asyncio.Semaphore(limit)
    async def work(i): async with sem: return await op(i)
    for t in asyncio.as_completed([work(i) for i in items]): yield await t
