import asyncio, functools

def retry_async(retries=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(retries):
                try: return await f(*a, **k)
                except Exception: 
                    if i == retries - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def bounded_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    async def task(x): 
        async with sem: return await asyncio.sleep(0.01, result=x)
    for i in range(0, len(items), limit):
        chunk = items[i:i + limit]
        yield await asyncio.gather(*(task(x) for x in chunk))
