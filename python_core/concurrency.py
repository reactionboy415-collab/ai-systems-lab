import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(attempts):
                try: return await f(*a, **k)
                except Exception: await asyncio.sleep(0.1)
            return await f(*a, **k)
        return wrapper
    return decorator

async def throttled_stream(items, limit, worker_fn):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield await retry(2)(worker_fn)(item)
