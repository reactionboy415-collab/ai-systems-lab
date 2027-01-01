# Resilient Worker Pattern
To handle transient failures in distributed queues, implement these three pillars:

1. **Idempotency Keys**: Use `X-Idempotency-Key` to prevent duplicate processing.
2. **Exponential Backoff**: Increase wait time ($2^n$) to allow recovery.
3. **Jitter**: Add randomness to avoid "thundering herd" spikes.

```python
import time, random

def backoff_with_jitter(attempt, cap=32):
    # Full Jitter: random between 0 and min(cap, 2^attempt)
    wait = random.uniform(0, min(cap, 1 * (2 ** attempt)))
    time.sleep(wait)

# Worker Logic:
# if cache.exists(idempotency_key): return success
# try: process_job() 
# except TransientError: backoff_with_jitter(retry_count)
```
