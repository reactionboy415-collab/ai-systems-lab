import asyncio, functools

def async_retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception:
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def bounded_stream(sem, items):
    for item in items:
        async with sem:
            yield await asyncio.sleep(0, result=item)
