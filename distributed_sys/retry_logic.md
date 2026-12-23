### Distributed Retry Strategy
Combine exponential backoff, jitter, and idempotency for robust queues.

```python
import time, random

def execute_task(request_id, retry_count):
    # Exponential backoff with jitter
    sleep_sec = (2 ** retry_count) * random.random()
    time.sleep(sleep_sec)

    # Idempotency key check
    if not cache.set(f"idemp:{request_id}", "locked", nx=True, ex=3600):
        return "Already Processed"

    return worker_logic()
```
Use `nx=True` to ensure only one worker processes the unique key.
