import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **kw):
            for i in range(attempts):
                try: return await f(*a, **kw)
                except Exception:
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def stream_safe(items, limit=5):
    sem = asyncio.Semaphore(limit)
    @retry(2)
    async def process(x):
        async with sem: return x
    for item in items: yield await process(item)
