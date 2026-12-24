import asyncio, functools

def async_retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
        return wrapper
    return decorator

async def safe_batch_stream(items, limit=10):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield await asyncio.sleep(0, result=item)
