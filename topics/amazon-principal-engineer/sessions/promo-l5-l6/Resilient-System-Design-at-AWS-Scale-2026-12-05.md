# Resilient System Design at AWS Scale — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L5 → L6: SDE III, Senior Engineer → Resilient System Design at AWS Scale
> **Level:** intermediate

---

## Positioning
At L5 you design features that work and degrade sensibly when a dependency fails. At L6 you are expected to design services whose *failures are contained*: a bad deployment, a poison request or a noisy customer should affect a bounded slice of customers, and the loss of an Availability Zone should not require any action to stay up. The vocabulary for this is public in AWS writing (the Amazon Builders' Library and Well-Architected guidance): cells, shuffle sharding, static stability, and limits with throttling. The L6 bar is applying them with numbers and explaining the tradeoffs in review.

## Core Mechanism

### 1. Cells and shuffle sharding
- **Blast radius is the design target.** Ask "when this breaks, what fraction of customers is affected?" and design to make that fraction small.
- **Cell-based architecture.** Run many independent, identical copies (cells) of the full stack, each serving a subset of customers. A thin routing layer maps each customer to a cell. A failure, bad deploy or overload in one cell affects only that cell's customers. Deploy changes one cell at a time.
- **Cell tradeoffs.** You need a very simple, highly available router; cells have a maximum size you must test; cross-cell operations (global queries, customer migration between cells) become harder; capacity is fragmented, so each cell needs its own headroom.
- **Shuffle sharding.** Instead of placing each customer on one shard, assign each customer a random combination of k workers out of n. With n = 8 and k = 2 there are C(8,2) = 28 combinations, so two customers share the exact same pair with probability 1/28. A poison-pill customer that takes down its two workers fully affects only customers with that same pair; others lose at most one worker and keep working, especially if clients retry on another worker.
- **The combinatorics scale fast.** C(100,5) is about 75 million combinations, so with many workers almost every customer gets a unique shard, and a single bad customer's impact on others becomes very small.

### 2. Static stability
- **Definition.** A statically stable system keeps working during a failure *without needing to change anything*: no scaling up, no new instances, no configuration pushes, no calls to a control plane.
- **Pre-provision for AZ loss.** If you run in three AZs and must survive losing one, the other two must already have enough capacity to carry the full load. That means running each AZ at no more than about two-thirds of its capacity in steady state, rather than relying on autoscaling during the event (which may be slow or impaired by the same failure).
- **Separate control plane from data plane.** The data plane (serving requests) should keep running on its last known good state if the control plane (provisioning, configuration) is down. EC2 is publicly described this way: running instances keep running even if the API to launch new ones is impaired.
- **Avoid hidden dependencies in the recovery path.** If failover needs a DNS change, a secrets fetch or a config service call, that dependency must be at least as available as what you are protecting. Prefer pushing state ahead of time and caching it locally.

### 3. Service limits and throttling
- **Every service has limits; make them explicit.** Per-customer quotas (requests per second, concurrent operations, resource counts) protect the service and other customers. AWS publishes service quotas for this reason.
- **Throttle at the front door.** A token bucket per customer (rate r tokens per second, burst capacity b) is the standard mechanism. Return a clear throttling error (HTTP 429 or a ThrottlingException) quickly, before doing expensive work.
- **Load shedding protects goodput.** When the server is overloaded, rejecting excess requests cheaply keeps latency for accepted requests within target. Serving every request slowly can drive goodput towards zero because clients time out and retry.
- **Clients must cooperate.** Retries use exponential backoff with jitter and a retry budget, so throttling does not cause synchronised retry storms. Retries amplify load at every layer; retry at one layer only.
- **Limits are part of the API contract.** Document them, expose current usage, and alarm before customers hit them.

## Analogy
Cells are like the watertight compartments of a ship: a breach floods one compartment, not the hull. Shuffle sharding is like assigning each passenger to two of eight lifeboats at random; if one passenger damages both of theirs, almost everyone else still has a working boat. Static stability is carrying enough lifeboats before you sail rather than planning to build them during the storm.

What it does NOT cover: ship compartments do not need software deployments. In cell-based systems the most common "breach" is your own change, which is why deploying cell by cell matters as much as the partitioning itself.

## Worked Example
A team runs a multi-tenant API on 48 hosts across 3 AZs (16 per AZ). Peak load is 24,000 RPS; each host handles 750 RPS at target utilisation.

```text
Static stability check (lose 1 of 3 AZs)
  Survivors: 32 hosts x 750 = 24,000 RPS  -> exactly peak, no headroom; add growth margin.
  With 20% margin: need 28,800 RPS on 2 AZs -> 39 hosts -> 20 per AZ -> 60 hosts total.

Shuffle sharding (per tenant, k = 4 of n = 60 hosts)
  Combinations C(60,4) = 487,635
  P(another tenant has the identical 4 hosts) = 1 / 487,635
  Poison tenant kills its 4 hosts -> other tenants lose at most a few of their 4
  and stay up if clients retry on a different host.

Throttling
  Default per-tenant token bucket: 500 RPS, burst 1,000. Excess -> 429 in < 5 ms.
  Clients: exponential backoff + full jitter, max 3 attempts, SDK-level only.

Cells (future)
  When a single deployment's blast radius is unacceptable: 6 cells of 10 hosts,
  router maps tenant -> cell, deploy 1 cell first and bake before the rest.
```

## Common Misconceptions
- "Autoscaling gives us AZ resilience." Scaling during an AZ event depends on a control plane that may be impaired; static stability pre-provisions instead.
- "Sharding and shuffle sharding are the same." Plain sharding puts each customer on one shard, so a poison customer takes down everyone on it; shuffle sharding gives each customer a nearly unique combination.
- "Throttling is bad for customers." Throttling a few requests quickly protects latency and availability for everyone, including the throttled customer's other requests.
- "Retries always improve availability." Uncoordinated retries amplify overload; use backoff, jitter and budgets.
- "Cells remove all shared risk." The router, shared dependencies and global configuration can still fail everything; keep them minimal and deploy them carefully.

## Socratic Check
1. With 8 workers and each customer on a random 2-worker shuffle shard, what fraction of other customers are fully affected when one customer's poison request crashes its two workers?
<details><summary>Answer</summary>Only customers with the identical pair are fully affected: 1 in C(8,2) = 1/28, about 3.6%. Customers sharing one of the two workers lose half their capacity but stay available if clients retry on the other worker. With plain sharding into 4 shards of 2, it would be 25%.</details>

2. Your service autoscales and normally runs each of three AZs at 80% utilisation. Is it statically stable to the loss of one AZ? What would you change?
<details><summary>Answer</summary>No. Total load is 3 × 0.8 = 2.4 zone-capacities; after losing one AZ it lands on 2 zones, i.e. 120% each, so the service only survives if it can scale up during the event. Run each AZ at or below about 66% (minus margin) so the surviving two carry peak without any action, and keep autoscaling only as a supplement.</details>

---

## Quick Summary
- Design for small blast radius: cells isolate whole stacks; shuffle sharding gives customers near-unique worker combinations.
- C(n,k) sets shuffle-shard isolation; it grows very quickly with n.
- Static stability: survive failures without needing to change anything; pre-provision for AZ loss and keep the data plane independent of the control plane.
- Explicit per-customer limits, token-bucket throttling and load shedding protect goodput.
- Clients use backoff, jitter and retry budgets.

## Next Steps
- Practise: `/learn:practice Resilient System Design at AWS Scale`
- Quiz: `/learn:quiz Resilient System Design at AWS Scale`
