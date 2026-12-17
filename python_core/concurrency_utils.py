import asyncio, functools

def async_retry(retries=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kwargs):
            for i in range(retries):
                try: return await f(*args, **kwargs)
                except Exception as e:
                    if i == retries - 1: raise e
        return wrapper
    return decorator

async def memory_safe_process(data_stream, limit=5):
    sem = asyncio.Semaphore(limit)
    for item in data_stream:
        async with sem:
            yield f"Processed: {item}"
