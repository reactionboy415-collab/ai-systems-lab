import asyncio, functools

def retry(retries=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **kw):
            for i in range(retries):
                try: return await f(*a, **kw)
                except Exception as e:
                    if i == retries - 1: raise e
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def semaphore_generator(items, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield item
