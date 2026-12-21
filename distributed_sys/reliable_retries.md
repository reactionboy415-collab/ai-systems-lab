### Reliable Worker Pattern

```python
def handle_task(task_id, attempt):
    # Idempotency check using external state
    if store.exists(f"idemp:{task_id}"): return

    try:
        api.call(task_id)
        store.set(f"idemp:{task_id}", "done")
    except RetriableError:
        # Exponential Backoff with Full Jitter
        wait = min(300, (2 ** attempt)) * random.random()
        queue.push(task_id, attempt + 1, delay=wait)
```
