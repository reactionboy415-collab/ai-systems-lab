import asyncio
from functools import wraps

def retry_async(attempts=3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def bounded_generator(items, semaphore):
    async with semaphore:
        for item in items:
            yield item
