# Distributed Resiliency Patterns

### Exponential Backoff with Full Jitter
```python
import random

def get_next_delay(attempt: int, base: int = 1, cap: int = 60) -> float:
    temp = min(cap, base * 2 ** attempt)
    return random.uniform(0, temp)
```

### Idempotency in Worker Queues
To prevent side-effects during retries, implement the following:
1. Client generates a unique `idempotency_key` per request.
2. Worker uses `SET idempotency_key {status} NX EX 86400` in Redis.
3. If key exists and status is 'done', skip processing.
4. If key is new, process job and update status to 'done'.
This ensures safety even if the message is delivered multiple times.
