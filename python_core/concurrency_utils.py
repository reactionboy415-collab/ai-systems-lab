import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(attempts):
                try: return await f(*a, **k)
                except Exception:
                    if i == attempts - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def bounded_stream(items, n=5):
    sem = asyncio.Semaphore(n)
    @retry(attempts=2)
    async def task(x):
        async with sem: return x * 2
    for i in items: yield await task(i)
