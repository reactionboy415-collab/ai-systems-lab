import asyncio
from functools import wraps
def retry(limit=3):
    def decorator(f):
        @wraps(f)
        async def w(*a, **k):
            for i in range(limit):
                try: return await f(*a, **k)
                except Exception:
                    if i == limit - 1: raise
        return w
    return decorator

async def safe_gen(items, sem):
    @retry(limit=2)
    async def task(v):
        async with sem: return v
    for i in items: yield await task(i)
