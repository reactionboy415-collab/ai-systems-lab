import asyncio, functools

def retry(retries=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == retries - 1: raise
                    await asyncio.sleep(0.5)
        return wrapper
    return decorator

async def throttled_gen(items, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield await asyncio.sleep(0, result=item)
