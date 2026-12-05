# Reliability & Peak-Season Readiness — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L6 → L7: Staff Developer, Technical Leadership → Reliability & Peak-Season Readiness
> **Level:** intermediate

---

## Positioning
At L6 you make your project survive production: tests, alerts, a rollback plan. At L7 you own whether your team's whole area is ready for the predictable peaks of commerce, above all Black Friday/Cyber Monday (BFCM) and large flash sales, which Shopify has publicly described preparing for months in advance with load testing and game days. The bar is evidence: a capacity number derived from data, load tests that prove it, failure drills that show the team can respond, and a short list of known risks with owners.

## Core Mechanism

### 1. Capacity planning: from last peak to this peak
- **Start from observed peaks, not averages.** Use last year's peak minute (requests, checkouts, job enqueues, database writes) for your area, broken down by the paths that matter: storefront reads, cart and checkout writes, admin, webhooks, background jobs.
- **Project forward.** Target = last peak × expected growth × safety factor. Growth comes from business forecasts; the safety factor (often 1.5-2x) covers forecast error and flash-sale spikes on a single large shop.
- **Find the binding constraint per path.** Every request crosses tiers: web workers, job workers, database primaries and replicas, caches, queues, and external quotas such as payment gateways. The tier with the lowest ceiling sets the real capacity. Sharded or pod-based architectures add a second dimension: one hot shop concentrates load on one shard, so check per-shard headroom, not just fleet totals.
- **Know your levers.** For each constraint, write down what you can do before peak (add capacity, cache, move work to async jobs, reduce query cost) and during peak (shed or defer non-critical work, throttle per shop, turn off expensive features via flags).

### 2. Load testing: prove it, do not assume it
- **Test realistic traffic shapes.** Scripted flash-sale scenarios (many buyers hitting one shop's checkout at once) find different bottlenecks than evenly spread load. Include background jobs and webhooks, not just HTTP.
- **Ramp in steps and record each step.** At each step record throughput, p50/p99 latency and error rate. The *sustained capacity* is the highest step that still meets your SLOs, not the point where the system falls over.
- **Test in production-like conditions, safely.** Large commerce platforms commonly run load tests against production infrastructure with synthetic shops and orders, coordinated so real merchants are unaffected. Have an abort switch and a named person watching it.
- **Treat every test as a finding generator.** The output is a list of bottlenecks with owners and fixes, then a re-test.

### 3. Game days: rehearse failure before it happens
- **Inject a realistic failure:** a database replica lagging, a cache cluster lost, a payment provider slow, a job queue backing up, a bad deploy needing rollback.
- **Practise the human response.** Does the alert fire? Does the on-call developer find the runbook? Do the degradation levers (feature flags, throttles, read-only modes) work and do people know who may pull them?
- **Measure and improve:** time to detect, time to mitigate, and every surprise. Fix runbooks, dashboards and alerts, then repeat.
- **Freeze and focus near peak.** Many teams reduce risky changes in the final weeks before peak and staff on-call more heavily during it; plan feature work around that window.

### Peak-readiness checklist
Last peak data by path; target with growth and safety factor; binding constraint per path and per shard; load test results at target; degradation levers tested; game day completed with fixes; runbooks and alerts reviewed; change-freeze dates known; on-call schedule; known risks with owners.

## Analogy
Peak readiness is like a stadium preparing for a final. You estimate the crowd from last year plus ticket sales, find the narrowest gate (not the average gate), run a full evacuation drill with real staff, and decide in advance which concessions close if the concourse gets crowded.

What it does NOT cover: a stadium's crowd is capped by tickets. Commerce traffic is not; one viral product on one shop can exceed any forecast, which is why per-shop throttling and isolation matter.

## Worked Example
A team owns order-confirmation work (emails, webhooks, inventory updates) that runs as background jobs after checkout.

```text
Peak-readiness summary: order-confirmation jobs

Last peak (busiest minute)     12,000 jobs/s enqueued
Growth forecast                x1.3
Safety factor                  x1.5
Target                         12,000 x 1.3 x 1.5 = 23,400 jobs/s

Tier ceilings (measured)
  job workers                  40,000 jobs/s
  DB primary writes (per pod)  ~3,000 jobs/s; hottest pod took 22% of load
  webhook delivery             30,000 jobs/s
  -> binding: hottest pod needs 23,400 x 0.22 = ~5,150/s vs 3,000/s ceiling

Load test (stepped, SLO: queue latency p99 < 60 s, error < 0.5%)
  10k ok | 15k ok | 20k p99 95 s (fail)  -> sustained capacity 15k jobs/s

Findings and fixes
  F1 inventory update does 4 writes per order; batch to 1    (owner: A, 2 wks)
  F2 webhook retries share a queue with confirmations; split  (owner: B)
  F3 per-shop throttle for confirmation emails during spikes  (owner: C)

Game day (cache cluster loss)  detect 4 min, mitigate 19 min; runbook step 3 wrong -> fixed
Re-test after F1-F3: 25k sustained -> meets target
```

The fleet-wide numbers looked fine; the per-pod hotspot was the real constraint.

## Common Misconceptions
- "Autoscaling means we do not need peak planning." Databases, per-shard limits, queues and external quotas do not autoscale like web workers.
- "The load test passed because nothing crashed." Capacity is the highest load that meets SLOs, not the load at which things break.
- "Fleet-wide headroom is enough." One hot shop can saturate one shard while the fleet looks idle.
- "Game days are for the SRE team." Each team owning code in the critical path needs to practise its own response and levers.
- "More tests in the last week are safer." Late, large changes add risk; front-load fixes and freeze risky work near peak.

## Socratic Check
1. Your area's fleet-wide database utilization at last peak was 40%, yet the team expects problems this year. Why might they be right?
<details><summary>Answer</summary>Fleet averages hide skew. If a single large shop or flash sale concentrates writes on one shard or pod, that shard can saturate while the average stays low. Check per-shard peak utilization, the share of load on the hottest shard, and growth of the largest merchants, not just totals.</details>

2. A stepped load test shows p99 within SLO up to 60k RPS, p99 2x over SLO at 70k RPS, and failures at 80k. What capacity do you report, and what next?
<details><summary>Answer</summary>Report 60k RPS as sustained capacity, since 70k breaks the SLO. Then find the bottleneck that appeared between 60k and 70k (from traces and tier metrics), fix or add capacity, and re-test. If the target exceeds 60k, plan degradation levers in case fixes are not ready before peak.</details>

---

## Quick Summary
- Target capacity = last peak × growth × safety factor, per critical path.
- The binding constraint is the lowest-ceiling tier, checked per shard as well as fleet-wide.
- Stepped load tests define sustained capacity as the highest load that meets SLOs; every test yields owned findings.
- Game days rehearse detection, mitigation and degradation levers, then fix the gaps.
- Plan around a pre-peak change freeze and heavier on-call coverage.

## Next Steps
- Practise: `/learn:practice Reliability & Peak-Season Readiness`
- Quiz: `/learn:quiz Reliability & Peak-Season Readiness`
