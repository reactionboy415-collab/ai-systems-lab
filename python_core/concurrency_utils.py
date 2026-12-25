import asyncio
from functools import wraps
def retry(n=3):
    def deco(f):
        @wraps(f)
        async def wrap(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception: 
                    if i == n - 1: raise
        return wrap
    return deco
async def bounded_gen(f, items, limit):
    sem = asyncio.Semaphore(limit)
    async def work(i):
        async with sem: return await f(i)
    for task in asyncio.as_completed([work(i) for i in items]):
        yield await task
