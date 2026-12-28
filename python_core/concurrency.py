import asyncio, functools

def retry(attempts=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await func(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def bounded_stream(items, limit, coro_func):
    sem = asyncio.Semaphore(limit)
    for item in items:
        async with sem:
            yield await coro_func(item)
