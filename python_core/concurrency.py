import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **kw):
            for i in range(attempts):
                try: return await f(*a, **kw)
                except Exception:
                    if i == attempts - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def bounded_stream(items, limit):
    sem = asyncio.Semaphore(limit)
    @retry(attempts=5)
    async def task(x):
        async with sem: return x * 2
    for item in items: yield await task(item)
