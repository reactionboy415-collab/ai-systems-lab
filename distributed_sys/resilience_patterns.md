# Resilience Patterns

```python
def execute_task(task_id, attempt=0):
    try:
        # Idempotency key ensures side-effects only happen once
        key = f"idemp_{task_id}"
        return worker_process(task_id, idempotency_key=key)
    except RetriableError:
        if attempt < 3:
            # Exponential backoff (2^n) + random jitter
            wait = (2 ** attempt) + random.random()
            time.sleep(wait)
            return execute_task(task_id, attempt + 1)
        raise
```

- **Idempotency**: Prevents duplicate executions during retries.
- **Jitter**: Randomizes delay to desynchronize worker traffic.
