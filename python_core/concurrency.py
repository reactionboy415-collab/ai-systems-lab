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

async def throttled_gen(items, limit=5):
    sem = asyncio.Semaphore(limit)
    @retry(2)
    async def process(item):
        async with sem: return item
    for item in items:
        yield await process(item)
