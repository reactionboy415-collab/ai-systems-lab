### Distributed Resiliency Implementation

```python
import random, time

def robust_retry(task_func, task_id, max_retries=5):
    # Idempotency key ensures exactly-once semantics in worker queues
    idempotency_key = f"req_{task_id}"
    for attempt in range(max_retries):
        try:
            return task_func(idempotency_key)
        except Exception as e:
            if attempt == max_retries - 1: raise e
            # Exponential backoff with full jitter: sleep = random(0, base * 2^attempt)
            sleep_time = random.uniform(0, min(10, 2 ** attempt))
            time.sleep(sleep_time)

# Usage: robust_retry(process_payment, "tx_9987")
```
