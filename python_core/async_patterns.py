import asyncio, functools

def async_retry(retries=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == retries - 1: raise e
                    await asyncio.sleep(0.1 * (2 ** i))
        return wrapper
    return decorator

async def bounded_stream(iterable, semaphore):
    async with semaphore:
        for item in iterable:
            yield item
            await asyncio.sleep(0)
