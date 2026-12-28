# Resilient Worker Patterns

```javascript
// Exponential Backoff with Full Jitter
const getDelay = (retry) => {
  const temp = Math.min(30000, Math.pow(2, retry) * 1000);
  return Math.floor(Math.random() * temp);
};

async function processWithRetry(job) {
  const exists = await db.checkIdempotency(job.key);
  if (exists) return;

  try {
    await externalService.call(job.data);
    await db.markComplete(job.key);
  } catch (err) {
    await queue.enqueue(job, { delay: getDelay(job.attempts++) });
  }
}
```
