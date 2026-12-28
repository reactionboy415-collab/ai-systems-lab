# Resilient Worker Patterns

To prevent thundering herds in distributed queues, use **Exponential Backoff with Full Jitter**:
```python
def get_sleep_time(attempt, base=1, cap=60):
    v = min(cap, base * (2 ** attempt))
    return random.uniform(0, v)
```

**Idempotency Keys** ensure safety during retries:
1. Client generates a unique `idempotency_key` (UUID).
2. Worker checks key in a distributed cache (e.g., Redis).
3. If key exists, return stored result; else, process and store.

This combination ensures that failed queue consumers do not overwhelm downstream services while maintaining strict operational consistency.
