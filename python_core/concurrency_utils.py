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

async def safe_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    @retry(2)
    async def worker(x):
        async with sem: return x * 10
    for i in range(0, len(items), limit):
        yield await asyncio.gather(*(worker(x) for x in items[i:i+limit]))
