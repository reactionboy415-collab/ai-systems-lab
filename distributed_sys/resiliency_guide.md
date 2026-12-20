# Resilient Distributed Task Pattern

To handle transient failures without overloading downstream services:

- **Idempotency Keys**: Use UUIDs to ensure "exactly-once" side effects.
- **Worker Queues**: Buffer requests to smooth traffic spikes.
- **Jittered Backoff**: Prevent thundering herds with randomized delays.

```typescript
const backoff = (n: number) => {
  const base = Math.min(30000, 100 * Math.pow(2, n));
  return base * (0.5 + Math.random());
};
// Use with 'X-Idempotency-Key' in distributed worker queues.
```
