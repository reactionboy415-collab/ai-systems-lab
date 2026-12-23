import asyncio, functools

def retry(attempts=3):
    def decorator(f):
        @functools.wraps(f)
        async def wrapper(*args, **kw):
            for i in range(attempts):
                try: return await f(*args, **kw)
                except Exception: 
                    if i == attempts - 1: raise
        return wrapper
    return decorator

class SafeStreamer:
    def __init__(self, limit=5):
        self.sem = asyncio.Semaphore(limit)
    @retry(2)
    async def process(self, data):
        async with self.sem: return f"processed_{data}"
    async def run(self, items):
        for item in items: yield await self.process(item)
