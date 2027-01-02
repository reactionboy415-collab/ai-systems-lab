# Distributed Reliability Patterns

Use idempotency keys and jittered backoff for worker queues:

```javascript
async function safeExecute(task, retryCount = 0) {
  const idempKey = `task:${task.id}`;
  if (await cache.exists(idempKey)) return;
  try {
    await doWork(task);
    await cache.set(idempKey, true, 'EX', 3600);
  } catch (err) {
    const delay = Math.min(10000, 2**retryCount * 1000);
    const jitter = Math.random() * delay;
    setTimeout(() => safeExecute(task, ++retryCount), jitter);
  }
}
```
