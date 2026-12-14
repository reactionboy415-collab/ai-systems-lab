### Reliable Task Processing
```javascript
async function executeTask(task, attempt = 0) {
  const { idempotencyKey, payload } = task;
  if (await cache.get(idempotencyKey)) return; 
  try {
    await db.save(payload);
    await cache.set(idempotencyKey, 'DONE', 'EX', 86400);
  } catch (err) {
    if (attempt >= 5) throw new Error('Max retries');
    const backoff = Math.pow(2, attempt) * 100;
    const jitter = Math.random() * 50;
    await new Promise(r => setTimeout(r, backoff + jitter));
    return executeTask(task, attempt + 1);
  }
}
```
