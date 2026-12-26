import asyncio
from functools import wraps

def retry(times):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for _ in range(times - 1):
                try: return await func(*args, **kwargs)
                except Exception: pass
            return await func(*args, **kwargs)
        return wrapper
    return decorator

async def bounded_stream(sem, data_stream):
    async with sem:
        for item in data_stream:
            yield f"processed_{item}"
            await asyncio.sleep(0)
