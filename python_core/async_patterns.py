import asyncio, functools

def retry_async(limit=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(limit):
                try: return await f(*args, **kwargs)
                except Exception as e: 
                    if i == limit - 1: raise e
        return wrapper
    return decorator

async def throttled_generator(items, concurrency=5):
    sem = asyncio.Semaphore(concurrency)
    @retry_async(3)
    async def task(x): 
        async with sem: return await asyncio.sleep(0.01, x * 2)
    for item in items: yield await task(item)
