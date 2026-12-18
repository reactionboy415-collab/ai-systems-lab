import asyncio, functools
def retry(n):
    def d(f):
        @functools.wraps(f)
        async def w(*a, **k):
            for i in range(n):
                try: return await f(*a, **k)
                except Exception:
                    if i == n-1: raise
            return w
        return d
async def safe_gen(it, limit):
    sem = asyncio.Semaphore(limit)
    @retry(3)
    async def op(x):
        async with sem: return x * 2
    for x in it: yield await op(x)
