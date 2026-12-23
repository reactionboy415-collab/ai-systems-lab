import asyncio, functools

def async_retry(limit=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(limit):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == limit - 1: raise
        return wrapper
    return decorator

async def memory_safe_stream(items, concurrency_limit):
    sem = asyncio.Semaphore(concurrency_limit)
    @async_retry(3)
    async def process(item):
        async with sem: return item
    for item in items: yield await process(item)
