import asyncio, functools
def retry(limit=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(limit):
                try: return await f(*a, **k)
                except Exception:
                    if i == limit - 1: raise
        return wrapper
    return decorator
async def safe_batch(items, size=5):
    sem = asyncio.Semaphore(size)
    @retry(2)
    async def task(x):
        async with sem: return x * 2
    for i in range(0, len(items), size):
        yield await asyncio.gather(*(task(item) for item in items[i:i+size]))
