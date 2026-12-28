import asyncio, functools
def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for i in range(times):
                try: return await func(*args, **kwargs)
                except Exception as e:
                    if i == times - 1: raise e
            return wrapper
        return decorator
    return decorator
async def memory_safe_stream(sem, data, task_fn):
    for item in data:
        async with sem:
            yield await task_fn(item)
# Usage: async for res in memory_safe_stream(asyncio.Semaphore(5), items, retry(3)(func)):
