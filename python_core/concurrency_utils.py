import asyncio, functools

def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(times):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == times - 1: raise
        return wrapper
    return decorator

async def safe_stream(items, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield item
