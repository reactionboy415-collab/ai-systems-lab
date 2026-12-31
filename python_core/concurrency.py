import asyncio, functools

def retry(retries=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(retries):
                try: return await f(*a, **k)
                except Exception as e:
                    if i == retries - 1: raise e
        return wrapper
    return decorator

async def stream_safe(items, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield item
