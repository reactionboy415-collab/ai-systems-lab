```python
import random, time, uuid
def safe_exec(fn, key=None, i=0):
    key = key or str(uuid.uuid4())
    if cache.has(key): return # Idempotency check
    try:
        res = fn()
        cache.set(key, 1) # Mark as processed
        return res
    except Exception:
        if i > 4: raise
        # Exponential backoff: 2^i + random jitter
        delay = (2 ** i) + random.random()
        time.sleep(delay)
        return safe_exec(fn, key, i + 1)
```
