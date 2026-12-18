```javascript
async function safeExecute(task, attempt = 0) {
  const { idempotencyKey, data } = task;
  const cached = await redis.get(idempotencyKey);
  if (cached) return JSON.parse(cached);
  try {
    const res = await service.call(data);
    await redis.set(idempotencyKey, JSON.stringify(res), 'EX', 3600);
    return res;
  } catch (err) {
    if (attempt > 4) throw err;
    const delay = Math.min(100 * (2 ** attempt), 5000);
    const jitter = Math.random() * (delay * 0.3);
    await new Promise(r => setTimeout(r, delay + jitter));
    return safeExecute(task, attempt + 1);
  }
}
```
