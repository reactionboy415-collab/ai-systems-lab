import asyncio, functools

def retry(retries=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == retries - 1: raise
        return wrapper
    return decorator

async def throttled_generator(items, limit=10):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            # Process chunk while respecting concurrency limits
            yield f"processed_{item}"
