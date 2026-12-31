import asyncio, functools

def retry(attempts: int = 3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(attempts):
                try: return await f(*args, **kwargs)
                except Exception as e:
                    if i == attempts - 1: raise e
        return wrapper
    return decorator

async def stream_processor(data: list, chunk_size: int, limit: int):
    sem = asyncio.Semaphore(limit)
    for i in range(0, len(data), chunk_size):
        async with sem:
            yield [x * 2 for x in data[i:i + chunk_size]]
