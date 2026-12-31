import asyncio, functools

def async_retry(attempts: int = 3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception: 
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def throttled_gen(items, limit: int):
    sem = asyncio.Semaphore(limit)
    async def worker(item):
        async with sem: return item
    for item in items:
        yield await worker(item)
