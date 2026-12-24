import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(attempts):
                try: return await f(*a, **k)
                except Exception:
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def throttled_stream(items, limit):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield item  # Memory-safe backpressure pattern
