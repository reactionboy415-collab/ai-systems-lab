### Resilient Worker Logic
```javascript
async function execute(job, attempt = 0) {
  const { id, payload } = job;
  if (await db.isProcessed(id)) return;

  try {
    await process(payload);
    await db.markAsProcessed(id);
  } catch (error) {
    if (attempt > 5) throw error;
    const backoff = Math.pow(2, attempt) * 1000;
    const jitter = Math.random() * backoff;
    await new Promise(res => setTimeout(res, jitter));
    return execute(job, attempt + 1);
  }
}
```
