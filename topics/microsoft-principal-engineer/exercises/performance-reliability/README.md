# Performance & Reliability — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
Your team owns a profile-lookup service that calls a downstream entitlement service on every request. Last week the entitlement service had a 4-minute latency spike (40 ms → 4 s). Your service went fully unavailable for 11 minutes, longer than the spike itself. The postmortem found: a 100 s default client timeout, 3 retries with fixed 100 ms delay in your client, another 3 retries at the API gateway, and an unbounded in-memory work queue. Your manager asks you to own the reliability fix and present it at the next design review.

## Your task
- [ ] Open `starter.py` and implement `backoff_delay` (capped exponential with full jitter), `RetryBudget`, and `call_with_retries` honouring a per-attempt timeout, an overall deadline, idempotency and the retry budget. Run `python3 starter.py` until all checks pass.
- [ ] Compute the worst-case amplification factor of the *old* retry setup at the entitlement service, and of your new design.
- [ ] Propose concrete numbers (per-attempt timeout, max attempts, retry budget, queue bound, circuit breaker thresholds) and justify each from the dependency's latency profile.
- [ ] Describe the backpressure behaviour when your service is itself overloaded: what callers receive and what work is dropped first.
- [ ] Write the profiling plan you would use to prove the 11-minute tail was thread-pool / connection exhaustion rather than CPU.

## Hints
<details><summary>Hint 1</summary>Full jitter: delay = random(0, min(cap, base × 2^attempt)). Inject the random function so tests are deterministic.</details>
<details><summary>Hint 2</summary>Amplification multiplies across layers: (1 + retries at layer A) × (1 + retries at layer B). Recovery took longer than the spike because queued and retried work kept arriving after the dependency recovered.</details>

## What good looks like
- Retries are limited to transient errors and idempotent operations, with jittered capped backoff.
- A single layer owns retries, with a budget, so worst-case amplification is close to 1×.
- Timeouts derive from observed dependency latency and an end-to-end deadline, never library defaults.
- Overload behaviour is explicit: bounded queues/bulkheads, fast 429/503 with `Retry-After`, priority shedding.
- Profiling plan distinguishes on-CPU sampling from wall-clock/async and thread-pool metrics.
- `starter.py` passes all self-checks.

## When you're done
Run `/learn:practice Performance & Reliability` in Claude Code and paste or point to your answer for feedback.
