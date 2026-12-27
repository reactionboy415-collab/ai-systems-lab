import asyncio, functools

def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(times):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == times - 1: raise e
                    await asyncio.sleep(0.1 * (i + 1))
        return wrapper
    return decorator

async def throttled_stream(items, sem, task):
    for item in items:  # Memory-safe iteration over source
        async with sem:
            yield await task(item)
