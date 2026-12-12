import asyncio, functools

def retry(n=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception:
                    if i == n - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def bounded_stream(items, limit):
    sem = asyncio.Semaphore(limit)
    @retry(2)
    async def task(x):
        async with sem: return x * 2
    for x in items: yield await task(x)
