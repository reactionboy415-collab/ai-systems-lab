### Resilient Task Processing
To prevent thundering herds and ensure exactly-once delivery in worker queues:

1. **Exponential Backoff**: Incrementally increase wait time between retries.
2. **Jitter**: Introduce randomness to desynchronize simultaneous retry bursts.
3. **Idempotency Keys**: Use unique request IDs to ensure operations are safe to repeat.

```python
def push_to_queue(task, attempt=0):
    try:
        # task.id serves as the idempotency key for the consumer
        return queue.push(task, id=task.id)
    except TransientError:
        if attempt > 5: 
            raise
        # Wait = 2^attempt + random jitter (0-1s)
        delay = (2 ** attempt) + random.random()
        time.sleep(delay)
        return push_to_queue(task, attempt + 1)
```
