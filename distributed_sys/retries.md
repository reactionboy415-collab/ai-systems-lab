### Resilient Task Execution
Implementation of backoff with full jitter and idempotency keys:
```python
import random, time
def safe_execute(task_id, idemp_key, attempt=0):
    if cache.exists(idemp_key): return cache.get(idemp_key)
    try:
        # Full Jitter: random(0, min(cap, base * 2^attempt))
        wait = random.uniform(0, min(300, 2 ** attempt))
        time.sleep(wait)
        res = worker_queue.process(task_id)
        cache.store(idemp_key, res)
        return res
    except TransientError:
        if attempt < 5: return safe_execute(task_id, idemp_key, attempt + 1)
        raise
```
