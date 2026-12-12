import asyncio, functools
def retry(times=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(times):
                try: return await f(*a, **k)
                except Exception:
                    if i == times - 1: raise
        return wrapper
    return decorator
async def bounded_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    async def work(x):
        async with sem: return x
    for i in range(0, len(items), 10):
        yield await asyncio.gather(*(work(x) for x in items[i:i+10]))
