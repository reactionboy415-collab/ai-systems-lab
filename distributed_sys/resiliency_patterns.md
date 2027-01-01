# Distributed Reliability Patterns

To prevent thundering herds and ensure exact-once processing:

```python
def process_with_retry(task, key, attempt=0):
    if cache.exists(key): return
    try:
        # Execute core logic and commit idempotency key
        execute(task)
        cache.set(key, "PROCESSED", ttl=86400)
    except TransientError:
        if attempt < 5:
            # Exponential backoff with full jitter
            delay = (2 ** attempt) * random.random()
            time.sleep(delay)
            return process_with_retry(task, key, attempt + 1)
        raise Failure("Max retries reached")
```
