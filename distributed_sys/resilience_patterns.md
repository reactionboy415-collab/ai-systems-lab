### Distributed Resilience Patterns

```javascript
async function safeExecute(task, key, attempt = 0) {
  const MAX_RETRIES = 5;
  const BASE_DELAY = 100;

  try {
    return await queue.process(key, task.action);
  } catch (err) {
    if (attempt >= MAX_RETRIES) throw err;

    const delay = Math.random() * (BASE_DELAY * 2 ** attempt);
    await new Promise(res => setTimeout(res, delay));

    return safeExecute(task, key, attempt + 1);
  }
}
```
