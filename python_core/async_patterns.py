import asyncio, functools

def chunk_gen(items, size):
    for i in range(0, len(items), size):
        yield items[i : i + size]

def with_concurrency_retry(retries=3, limit=5):
    sem = asyncio.Semaphore(limit)
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            async with sem:
                for i in range(retries):
                    try: return await f(*args, **kwargs)
                    except Exception:
                        if i == retries - 1: raise
                        await asyncio.sleep(1)
        return wrapper
    return decorator
