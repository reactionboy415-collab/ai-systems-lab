import asyncio, functools

def retry(n=3):
    def dec(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception:
                    if i == n-1: raise
                    await asyncio.sleep(0.1 * (2**i))
        return wrapper
    return dec

async def bounded_gen(items, limit=5):
    sem = asyncio.Semaphore(limit)
    for x in items:
        async with sem: yield await retry()(asyncio.sleep)(0) or x
