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

async def bounded_gen(data, limit=5):
    sem = asyncio.Semaphore(limit)
    async def worker(item):
        async with sem: return await asyncio.sleep(0, item)
    for x in data: yield await worker(x)
