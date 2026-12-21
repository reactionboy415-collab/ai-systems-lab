import asyncio, functools

def async_retry(attempts=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
        return wrapper
    return decorator

async def throttled_gen(data, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in data:
        async with sem:
            yield item
