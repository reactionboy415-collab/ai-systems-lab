import asyncio, functools

def async_retry(count=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(count):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == count - 1: raise e
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def resource_guarded_gen(items, semaphore):
    for item in items:
        async with semaphore:
            yield await asyncio.to_thread(lambda: item)
