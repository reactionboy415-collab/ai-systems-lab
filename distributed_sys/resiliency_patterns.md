### Distributed Retry Strategy

```python
import random, time

def process_job(payload, attempt, idempotency_key):
    # 1. Idempotency Check: prevent duplicate execution
    if not db.claim_key(idempotency_key): return

    try:
        perform_mutation(payload)
    except RetriableError:
        # 2. Exponential Backoff + Full Jitter
        # Formula: min(cap, base * 2^attempt) + random
        wait = min(300, (2 ** attempt)) + random.uniform(0, 1)
        
        # 3. Re-enqueue into Worker Queue
        queue.push(payload, attempt + 1, delay=wait)
```
