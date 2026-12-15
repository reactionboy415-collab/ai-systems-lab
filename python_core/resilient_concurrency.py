import asyncio, functools

def retry(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        for i in range(3):
            try: return await func(*args, **kwargs)
            except Exception:
                if i == 2: raise
                await asyncio.sleep(0.1)
    return wrapper

async def semaphore_generator(data, limit):
    """Streams data with memory-safe concurrency backpressure."""
    sem = asyncio.Semaphore(limit)
    for item in data:
        async with sem:
            # Simulates processing with retry logic
            yield await retry(asyncio.sleep)(0.01) or item
