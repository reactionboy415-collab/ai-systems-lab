```python
import time, random, uuid

def reliable_request(worker_fn, max_attempts=5):
    idempotency_key = uuid.uuid4()
    for attempt in range(max_attempts):
        try:
            return worker_fn(idempotency_key=idempotency_key)
        except Exception as err:
            if attempt == max_attempts - 1:
                raise err
            # Backoff with Full Jitter
            sleep = random.uniform(0, min(60, 2 ** attempt))
            time.sleep(sleep)

# Note: Use idempotency keys to safely retry in distributed queues.
# This ensures 'at-least-once' delivery becomes 'exactly-once' processing.
```
