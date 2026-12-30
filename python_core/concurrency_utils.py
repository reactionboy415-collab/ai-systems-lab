import asyncio, functools

def resourced_retry(sem: asyncio.Semaphore, retries: int = 3):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            async with sem:
                for i in range(retries):
                    try:
                        return await func(*args, **kwargs)
                    except Exception as e:
                        if i == retries - 1: raise
                        await asyncio.sleep(0.1 * (2 ** i))
        return wrapper
    return decorator
