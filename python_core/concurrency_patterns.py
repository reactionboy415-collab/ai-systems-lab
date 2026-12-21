import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*a, **k):
            for i in range(attempts):
                try: return await f(*a, **k)
                except Exception:
                    if i == attempts - 1: raise
        return wrapper
    return decorator

async def memory_safe_gen(sem, items):
    async with sem:
        for item in items:
            yield await asyncio.sleep(0, result=item)

# Example usage: async for x in memory_safe_gen(asyncio.Semaphore(5), range(100)): pass
