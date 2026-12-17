### Distributed Worker Resiliency

```python
import random, time

def execute_with_retry(task, id_key, attempt=0):
    # 1. Idempotency Guard
    if kv_store.get(id_key): return "Success"

    try:
        result = task.run()
        kv_store.set(id_key, result)
        return result
    except Exception:
        # 2. Exponential Backoff with Jitter
        wait = random.uniform(0, min(60, 2 ** attempt))
        time.sleep(wait)
        return execute_with_retry(task, id_key, attempt + 1)
```
