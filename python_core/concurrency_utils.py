import asyncio
from functools import wraps

def async_retry_sem(sem: asyncio.Semaphore, retries: int = 3):
    def decorator(f):
        @wraps(f)
        async def wrapper(*args, **kwargs):
            async with sem:
                for i in range(retries):
                    try: return await f(*args, **kwargs)
                    except Exception:
                        if i == retries - 1: raise
                        await asyncio.sleep(0.1)
        return wrapper
    return decorator

async def safe_gen(it):
    async for item in it: yield item
