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

async def bounded_gen(items, limit=5):
    sem = asyncio.Semaphore(limit)
    @retry()
    async def work(i):
        async with sem: return i * 2
    for x in items: yield await work(x)
