import asyncio, functools

def retry(n=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception:
                    if i == n - 1: raise
        return wrapper
    return decorator

async def throttled_generator(sem, iterable):
    """Memory-safe generator with semaphore backpressure."""
    for item in iterable:
        async with sem:
            yield item
