import asyncio, functools

def retry_async(attempts: int = 3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
                    await asyncio.sleep(2**i)
        return wrapper
    return decorator

async def throttled_generator(items, limit: int, worker):
    sem = asyncio.Semaphore(limit)
    async def safe_run(item):
        async with sem: return await worker(item)
    for item in items: yield await safe_run(item)
