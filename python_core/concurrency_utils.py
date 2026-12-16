import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception: 
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def bounded_stream(items, limit):
    sem = asyncio.Semaphore(limit)
    @retry(3)
    async def worker(x):
        async with sem: return x * 2
    for f in asyncio.as_completed([worker(i) for i in items]):
        yield await f
