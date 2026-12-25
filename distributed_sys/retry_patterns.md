### Distributed Reliability Pattern

```python
import time, random
def safe_retry(func, key, retries=5):
    for i in range(retries):
        try:
            # Ensure idempotency via unique request key check
            return func(idempotency_key=key)
        except Exception:
            # Exponential backoff with Full Jitter
            delay = random.uniform(0, min(60, 2 ** i))
            time.sleep(delay)
    raise Exception("Retry limit reached")

# Worker checks key in Redis/DB, then executes safe_retry.
# Prevents duplicate processing during network partitions.
```
