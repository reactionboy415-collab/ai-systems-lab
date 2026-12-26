import asyncio, functools

def retry(limit: int):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(limit):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == limit - 1: raise
                    await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def safe_stream(data, sem):
    @retry(3)
    async def proc(x):
        async with sem: return x
    for item in data: yield await proc(item)
