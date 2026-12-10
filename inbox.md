# Inbox

Raw takeaways go here during the week. Sort them into entries on Friday, then clear this file.

## Week of 2026-12-07
### W2 D4 (10 Dec) — API fundamentals: retries, circuit breaker, FastAPI
- Retry only retryable errors (429, timeout, connection, 5xx); never 400/401.
- Use full jitter on backoff so many clients don't retry in sync.
- Honour `Retry-After` on 429s before your own backoff.
- One retry layer: set the SDK's `max_retries=0` when you add your own; set a client timeout (SDK default is 10 min).
- Circuit breaker for outages: count failed requests (not retries), alert when it opens, don't let 4xx or 429 trip it.
- Every API you build gets a `/health` endpoint and maps upstream failures to 503, not 500.
- Gradio for stakeholder demos; FastAPI when another system calls it.
- Clear notebook outputs before committing; error messages can leak parts of keys.
