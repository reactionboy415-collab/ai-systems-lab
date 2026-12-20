### Resilience Design: Safe Job Retries

1. **Idempotency Key**: Each task includes a unique `request_id`. Workers check
   distributed storage (e.g., Redis) to ensure exactly-once processing.

2. **Exponential Backoff with Jitter**:
   Calculated as: `sleep = random(0, min(cap, base * 2**attempt))`
   This prevents synchronized retry spikes across multiple worker nodes.

3. **Queue Strategy**:
   - Job arrives with `idempotency_key` and current `attempt` count.
   - Worker checks if key exists in cache; if so, skips execution.
   - On failure, calculate jittered delay for the next attempt.
   - Re-queue message with a visibility timeout set to the delay.
   - Max retry threshold (e.g., 5) prevents infinite poison-pill loops.
   - Success results in committing the key with a 24h TTL.
