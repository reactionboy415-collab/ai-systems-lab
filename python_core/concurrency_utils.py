import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
                    await asyncio.sleep(0.01)
        return wrapper
    return decorator

async def sem_stream(items, limit):
    sem = asyncio.Semaphore(limit)
    async def worker(coro):
        async with sem: return await coro
    return (worker(i) for i in items)
