### Distributed Reliability Patterns
To prevent cascading failures and ensure consistency:

**Exponential Backoff & Jitter**
`sleep_time = min(cap, base * 2**attempt) + random_jitter`
This reduces pressure on downstream services during outages.

**Idempotency Keys**
Clients must provide a unique `X-Idempotency-Key` header.
Servers check the key in a distributed cache before execution
to prevent duplicate processing of the same request.

**Worker Queue Strategy**
1. Producer generates a unique job ID.
2. Worker claims job using an atomic database 'lock'.
3. Job results are cached using the ID to handle retries.
4. Worker acknowledges the task after persistence.
