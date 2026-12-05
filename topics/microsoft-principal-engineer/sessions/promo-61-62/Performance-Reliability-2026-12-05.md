# Performance & Reliability — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 61 → 62: Owning a Component → Performance & Reliability
> **Level:** intermediate

---

## Positioning
A 62 owns how their component behaves under load and when its dependencies misbehave. The promotion bar is not "wrote fast code" but "found the real bottleneck with evidence, and made sure a downstream failure does not become our outage".

## Core Mechanism

### Profiling: measure before you change
- **Start from the symptom and a number.** "P99 of `GetItems` rose from 180 ms to 900 ms in West Europe after Tuesday's deploy" is workable; "it feels slow" is not. Confirm with telemetry (SLI dashboards, traces) which span owns the time: your code, a dependency, or waiting (locks, thread pool, queue).
- **Pick the right profiler for the question:**
  - *CPU sampling* (PerfView, dotnet-trace, Visual Studio profiler, `perf`, py-spy) shows where on-CPU time goes. Read flame graphs by width, not depth.
  - *Wall-clock / async* profiling shows time blocked on I/O, locks or thread-pool starvation, which CPU sampling hides. In .NET, sync-over-async (`.Result`, `.Wait()`) under load is a classic cause of thread-pool starvation.
  - *Allocation / GC* profiling (dotnet-counters, dotnet-gcdump, PerfView GC stats) when you see high Gen2 collections or LOH churn.
  - *Continuous/production profiling* (e.g. Application Insights Profiler or an internal equivalent) catches problems that only appear on real traffic shapes.
- **Benchmark the fix, not the hunch.** Micro-benchmarks (BenchmarkDotNet) for hot functions; load tests (e.g. Azure Load Testing) for end-to-end. Compare percentiles before and after on the same workload, and watch for regressions elsewhere.
- **Little's Law** (concurrency = throughput × latency) explains why latency growth quietly consumes connections and threads: double the latency at the same RPS and you need double the in-flight capacity.

### Retries, timeouts and backpressure
- **Timeouts:** every outbound call has one, set from the dependency's observed latency (e.g. a bit above its P99.9), not the client library default (often 100 s or infinite). Propagate a **deadline/budget** down the call chain so a child never waits longer than the caller is still willing to.
- **Retries:** only for transient failures (timeouts, 503, 429 honouring `Retry-After`, connection resets) and only for **idempotent** operations or ones made idempotent with an idempotency key. Use **capped exponential backoff with jitter**; without jitter, clients retry in lockstep and form synchronised waves.
- **Retry amplification:** if each of 3 layers makes up to 3 attempts, one user request can become 27 calls to the bottom service exactly when it is struggling. Retry at one layer (usually closest to the failure), and use a **retry budget** (e.g. retries ≤ 10% of requests) so retries cannot multiply load.
- **Circuit breakers** stop calling a dependency that is failing and fail fast or degrade (cached/stale data) until probes succeed.
- **Backpressure:** when you are overloaded, say so early instead of queuing forever. Bound queues and concurrency (bulkheads per dependency), shed load with 429/503 + `Retry-After`, and prioritise (drop background work before interactive). An unbounded queue just converts overload into latency and memory exhaustion.
- **In .NET**, Polly / `Microsoft.Extensions.Http.Resilience` provide these policies; the skill is choosing the numbers and the layer, not the library.

## Analogy
A busy restaurant kitchen. Profiling is standing in the kitchen with a stopwatch rather than guessing which station is slow. Timeouts are "if the fish isn't up in 15 minutes, tell the table"; retries are re-firing an order; backpressure is the host saying "45-minute wait" at the door instead of seating everyone and letting the kitchen collapse.
**What it does not cover:** diners do not automatically re-order three times when food is late; software clients do, so retry amplification and jitter have no good kitchen equivalent.

## Worked Example
Incident: a storage-adjacent metadata service has a 6-minute regional Sev 2. Timeline from the postmortem:

1. A downstream index service has a GC pause storm; its latency goes from 40 ms to 3 s.
2. Your service's HTTP client uses the default 100 s timeout, so in-flight requests pile up (Little's Law: 3 s × 5k RPS = 15k concurrent calls). Thread pool starves; even health probes time out.
3. Your SDK makes up to 3 attempts and so does the gateway in front: the index service sees up to 9× load and cannot recover.

Your fix, reviewed in a design review:

```csharp
// Polly v8: strategies added first are OUTERMOST.
services.AddHttpClient<IndexClient>()
    .AddResilienceHandler("index", b =>
    {
        b.AddConcurrencyLimiter(permitLimit: 500, queueLimit: 100); // bulkhead: shed, don't pile up
        b.AddTimeout(TimeSpan.FromMilliseconds(800));                // total budget incl. retries
        b.AddRetry(new HttpRetryStrategyOptions {
            MaxRetryAttempts = 2,
            BackoffType = DelayBackoffType.Exponential,
            UseJitter = true,
            Delay = TimeSpan.FromMilliseconds(50) });
        b.AddCircuitBreaker(new HttpCircuitBreakerStrategyOptions {
            FailureRatio = 0.5, MinimumThroughput = 100,
            SamplingDuration = TimeSpan.FromSeconds(10),
            BreakDuration = TimeSpan.FromSeconds(5) });
        b.AddTimeout(TimeSpan.FromMilliseconds(250));                // per attempt, ~P99.9 of index
    });
```

Plus: remove the gateway's retries for this route (single retry layer), serve stale cached metadata when the breaker is open, and return 503 + `Retry-After` when the bulkhead is full. A load test injecting 3 s dependency latency now shows your P99 stays under 400 ms for cached reads and the index service sees ≤1.1× load.

## Common Misconceptions
- "Retries always improve reliability." Unbudgeted retries at several layers turn a slowdown into an outage.
- "Longer timeouts are safer." They hold resources longer and let a slow dependency exhaust your threads/connections.
- "The CPU profile shows nothing hot, so it's not our code." Blocking, lock contention and thread-pool starvation are invisible to on-CPU sampling.
- "A bigger queue absorbs spikes." Beyond a short buffer, an unbounded queue just adds latency and memory pressure; shed load instead.
- "Optimise the function that looks slow in code review." Without a profile you usually optimise the wrong thing.

## Socratic Check
1. Your service calls a dependency whose P99.9 is 120 ms; your own API promises callers a 1 s budget. What timeout and retry settings would you start from, and why?
<details><summary>Answer</summary>A per-attempt timeout somewhat above the dependency's P99.9 (say 150-250 ms), at most one or two retries with jittered backoff, and an overall deadline so total time stays under your 1 s budget minus your own work. Only retry idempotent calls on transient errors. Validate with fault-injection/load tests rather than trusting the numbers.</details>

2. Why does adding jitter to exponential backoff matter when thousands of clients see the same failure?
<details><summary>Answer</summary>Without jitter, all clients that failed at the same moment retry at the same moments (t+100 ms, t+200 ms...), producing synchronised spikes that re-overload the recovering service. Jitter spreads retries over time so recovery can actually happen.</details>

---

## Quick Summary
- Profile from a concrete symptom and number; choose CPU, wall-clock/async, or allocation profiling by question.
- Every outbound call needs a timeout tied to observed latency and a propagated deadline.
- Retry only transient, idempotent operations, with capped exponential backoff, jitter and a retry budget at a single layer.
- Backpressure (bounded queues, bulkheads, load shedding, circuit breakers) keeps a dependency's bad day from becoming yours.

## Next Steps
- Practise: `/learn:practice Performance & Reliability`
- Quiz: `/learn:quiz Performance & Reliability`
