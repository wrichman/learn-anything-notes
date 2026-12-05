# System Design at Service Scale — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 62 → 63: Senior SDE, Leading Projects → System Design at Service Scale
> **Level:** intermediate

---

## Positioning
At 62 you implement designs well; at 63 you are expected to *author* the design for a feature-sized service or subsystem and defend it in a design review. The bar is not cleverness but choosing a data model, a consistency story and a capacity plan you can justify with numbers, and naming what you gave up.

## Core Mechanism

### 1. Data modeling: start from access patterns, not entities
- **List the queries first.** Write every read and write path with its expected rate and latency target: "get job by id (p99 < 20 ms, 8k RPS)", "list jobs for tenant ordered by created time (p99 < 200 ms, 300 RPS)". The schema exists to serve these.
- **Pick the partition key deliberately.** In partitioned stores (Cosmos DB, Azure Table Storage, sharded SQL), the partition key decides scale-out, hot spots and which operations can be transactional. Good keys have high cardinality, spread load evenly, and keep data that must change atomically in the same partition. `tenantId` alone is a classic hot-partition trap when one tenant is 40% of traffic; `tenantId + bucket` or a synthetic key spreads it.
- **Cross-partition queries are a cost, not a feature.** Fan-out queries scale with partition count. If a frequent query needs them, add a secondary view (change-feed projection, materialized index) and accept that it is eventually consistent.
- **Design for evolution.** Version records (`schemaVersion`), make new fields optional, and plan migrations as expand → backfill → contract so old and new binaries can run side by side during a safe deployment that rolls ring by ring.
- **Bound everything.** Item size limits, list lengths, retention/TTL. Unbounded collections are the most common source of "worked in test, fell over in prod".

### 2. Consistency and availability tradeoffs
- **CAP is about partitions; PACELC is about everyday life.** During a network partition you choose consistency or availability. The rest of the time you choose latency or consistency. Most design-review arguments are really about the "else" half.
- **Name the consistency each operation needs.** Strong for money, quotas, idempotency ledgers and leader election; session or read-your-writes for user-facing edits; eventual for feeds, dashboards, search. Cosmos DB exposes this directly (strong, bounded staleness, session, consistent prefix, eventual); other stores make you build it.
- **Multi-region changes the math.** Strong consistency across regions costs a cross-region round trip per write. Typical patterns: single write region with regional read replicas, per-tenant home region, or multi-write with conflict resolution (last-writer-wins, merge, or app-level CRDT-like rules). Say which, and what happens on regional failover (RPO/RTO).
- **Idempotency and retries are part of consistency.** Every write API that can be retried needs an idempotency key or a natural idempotent form. Use optimistic concurrency (ETags) for read-modify-write instead of locks.
- **Degrade, don't die.** Decide in advance what the service does when a dependency is down: serve stale cache, queue writes, shed low-priority traffic, or fail fast. Write that behaviour down; it becomes your availability story.

### 3. Capacity planning
- **Model the load:** peak RPS = average × peak factor (often 2-5x for diurnal patterns), plus growth over the planning horizon (typically 12-18 months), plus headroom.
- **Find the binding constraint per tier:** CPU, memory, connections, IOPS, partition throughput (RU/s), or a downstream quota. The tier with the lowest ceiling sets your scale.
- **Plan for N+1 / zone loss.** If one availability zone of three fails, the remaining two must carry 100% of load, so steady-state utilization per zone should stay under roughly 66% minus a safety margin. Same logic for region failover.
- **Little's Law for concurrency:** in-flight requests = arrival rate × latency. 5,000 RPS at 200 ms means ~1,000 concurrent requests to size thread pools and connection limits for.
- **Validate with load tests and telemetry**, then set autoscale rules and quota requests (Azure subscription/core quotas can take time, so request early).

### Design-review checklist
Requirements and SLOs; access patterns with rates; data model and partition key; consistency per operation; failure modes and degradation; capacity math with headroom; rollout and migration plan; alternatives considered and why rejected.

## Analogy
A data model is a warehouse layout. If you shelve by product category but every order is picked by customer, pickers run across the whole building (cross-partition queries). Capacity planning is sizing the loading docks for the holiday peak with one dock closed for repairs.

What it does NOT cover: warehouses rarely face partial network partitions where two halves of the staff disagree about inventory; consistency tradeoffs have no clean physical analogue.

## Worked Example
A team in an Azure control-plane service is building "scheduled jobs": tenants schedule recurring operations; a dispatcher runs them.

Design-doc excerpt:

```text
Access patterns
  A1 CreateJob             write  200 RPS peak   p99 < 150 ms   strong (idempotency key)
  A2 GetJob(tenant, id)    read   6k RPS peak    p99 < 20 ms    session
  A3 ListJobs(tenant)      read   400 RPS peak   p99 < 200 ms   session
  A4 DueJobs(minute)       read   dispatcher, 60/min per shard   eventual OK (<5 s)

Data model (Cosmos DB)
  container jobs:      pk = tenantId          serves A1-A3 (single-partition)
  container schedule:  pk = dueMinute + shard(0..31)  projected via change feed, serves A4
  Rejected: pk=dueMinute only -> every job due at 00:00 lands in one hot partition

Capacity (18-month horizon)
  A2: 6k RPS x 1.5 growth = 9k RPS; ~1 RU point read -> ~9k RU/s
  writes incl. projection: 200 x 1.5 x ~10 RU x 2 containers = ~6k RU/s
  provision with autoscale max ~25k RU/s (headroom + zone loss), alert at 70%
  dispatcher: 3 zones, each sized to carry 50% of peak -> survives 1 zone loss

Failure modes
  Change-feed lag > 30 s -> dispatcher falls back to scanning jobs by tenant (rate limited)
  Region outage -> jobs home to one write region; failover RPO ~ seconds, jobs may run late, never twice (dispatch ledger with ETag)
```

The review discussion will focus on the hot-partition rejection, the dispatch ledger (exactly-once *effect* via idempotency, not exactly-once delivery), and whether 25k RU/s is justified.

## Common Misconceptions
- "We'll pick the partition key later." Changing it usually means a full data migration; it is the hardest decision to reverse.
- "Strong consistency everywhere is safer." It costs latency and availability, especially multi-region; reserve it for operations that need it.
- "Autoscale replaces capacity planning." Autoscale reacts to load you planned for; it does not fix quotas, cold-start time, hot partitions or downstream limits.
- "CAP means pick two." You always tolerate partitions; the real choice is behaviour during a partition, plus latency vs consistency otherwise.
- "Average load is the design point." Design for peak, growth and the loss of a zone.

## Socratic Check
1. Your service stores per-tenant documents keyed by `tenantId`. One tenant now generates 35% of traffic and you see throttling only on their partition. What are two options and their costs?
<details><summary>Answer</summary>Option 1: a synthetic key such as `tenantId + hash(docId) % N`, which spreads load but turns tenant-wide queries into N-way fan-outs and removes single-partition transactions across buckets. Option 2: move the large tenant to a dedicated container/account (cell) with its own throughput, which isolates noisy-neighbour impact but adds operational surface and routing logic. Either way, a data migration is needed, so plan expand/backfill/contract.</details>

2. You need 4,000 RPS at peak in a three-zone deployment and each instance handles 250 RPS at target utilization. How many instances do you deploy?
<details><summary>Answer</summary>To survive losing one zone, the remaining two zones must carry 4,000 RPS: 16 instances across two zones, so 8 per zone, and 24 total across three zones (before any growth or safety margin). Deploying only 16 total would leave you short by a third on zone loss.</details>

---

## Quick Summary
- Derive the data model from access patterns with rates and latency targets; the partition key is the critical, hardest-to-reverse choice.
- Choose consistency per operation; multi-region and failover behaviour must be explicit.
- Idempotency keys and ETags make retries and concurrency safe.
- Capacity = peak × growth + headroom, sized to survive a zone or region loss, checked against the tightest constraint.
- A good design doc names rejected alternatives and failure modes.

## Next Steps
- Practise: `/learn:practice System Design at Service Scale`
- Quiz: `/learn:quiz System Design at Service Scale`
