# Designing for Flash-Sale Scale — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L5 → L6: Senior Developer, Owning Projects → Designing for Flash-Sale Scale
> **Level:** intermediate

---

## Positioning
At L5 you make a feature work and keep it fast for typical shops. At L6 you design the feature so it survives the worst day: a single merchant's product drop sending a huge spike of buyers to one storefront in seconds, or the whole platform at its Black Friday/Cyber Monday peak. Shopify's public engineering writing describes the core ideas: shops partitioned into isolated *pods* (each with its own set of datastores), protection against noisy neighbours, aggressive caching of storefront reads, and queueing or throttling to keep checkout healthy. You are expected to apply these patterns in your own designs and justify them with numbers.

## Core Mechanism

### 1. Pods and sharding
- **Shard by tenant.** In a multi-tenant commerce platform, almost every query is scoped to one shop, so the shop id is the natural shard key. Shopify has publicly described grouping shops into pods: each pod has its own primary database and related stores, and a shop lives in exactly one pod.
- **Isolation is the point.** A pod failing or overloaded affects the shops on it, not everyone. This bounds the blast radius of a bad query, a hot shop or a datastore failure.
- **Routing.** Every request must find its shop's pod quickly, typically via a lookup (domain or shop id → pod) that is itself highly cached.
- **Rebalancing.** Shops grow unevenly, so moving a shop between pods with minimal downtime is a core capability (Shopify has open-sourced Ghostferry, a tool for this kind of MySQL data movement). Design your tables so all of a shop's rows carry the shop id and can move together.
- **Cross-shop work is the exception.** Global tables (for example, account-level data) and analytics across shops do not fit the pod model and need separate stores or pipelines. Keep shop-scoped features shop-scoped.

### 2. Hot shops and flash sales
- **The skew problem.** Average load per shop is small, but a flash sale concentrates huge traffic on one shop, one product and one inventory row. Sharding spreads tenants; it does not spread one hot tenant.
- **Protect the neighbours.** Per-shop rate limits and fair scheduling stop one hot shop from exhausting shared resources (connections, workers, CPU) on its pod. Circuit breakers and bulkheads (Shopify open-sourced Semian for this in Ruby) fail fast when a dependency is unhealthy instead of tying up every worker.
- **Contention on inventory.** Thousands of buyers decrementing the same inventory row serialise on a lock. Options: atomic conditional updates (`UPDATE ... SET available = available - 1 WHERE id = ? AND available >= 1`), short reservations with expiry, or splitting stock across several counters. Never read-then-write without a condition.
- **Admission control.** If checkout can complete N orders per second for a shop, letting 50N in just creates timeouts. A queue or waiting room that admits buyers at a sustainable rate gives a better experience and protects the database. Shopify has publicly described a checkout queue/throttle for high-demand moments.
- **Degrade gracefully.** Decide what to drop first: recommendations, recently viewed, non-critical webhooks and analytics events can be delayed or shed so cart and checkout keep working.

### 3. Caching and queues
- **Cache the read-heavy, shop-public data.** Storefront pages, product and collection data are read far more than written. Page and fragment caches, edge caching, and object caches (for example, identity_cache, open-sourced by Shopify, for ActiveRecord lookups) keep the database for writes and checkout.
- **Plan for invalidation and stampedes.** A sale often starts with a price or inventory change that invalidates the hottest keys at the worst moment. Use request coalescing (one rebuild, many waiters), short TTLs with stale-while-revalidate, and pre-warming before a known launch.
- **Do the minimum synchronously.** In checkout, only what the buyer must wait for (payment authorisation, inventory decrement, order record) happens in the request. Emails, webhooks, analytics, fulfilment requests go to background queues.
- **Queues need back-pressure.** A queue absorbs spikes only if consumers can eventually catch up. Monitor queue depth and age, give critical jobs separate queues and workers, and make jobs idempotent because retries will happen.
- **Do the math.** Peak RPS × (1 − cache hit rate) = database reads per second. A drop from 95% to 80% hit rate quadruples database reads.

### Flash-sale design checklist
Shard key and pod impact; per-shop limits; inventory contention strategy; admission control; cache hit rate at peak and invalidation plan; what runs synchronously vs in queues; degradation order; load test at expected peak.

## Analogy
Pods are separate supermarkets in a chain: a problem in one store does not close the others. A flash sale is a celebrity signing in one store: you cannot fix it by opening more stores. You need a queue outside the door, more tills for that store, a rule that one shopper can only buy so many items, and the shelves pre-stocked before the doors open.

What it does NOT cover: shoppers in a physical queue can see the line. Online, buyers retry and refresh, multiplying load, so admission control must also absorb retries.

## Worked Example
A merchant announces a limited sneaker drop: 5,000 pairs at 12:00. Expected 400,000 buyers in the first minute.

```text
Load model (first minute)
  Storefront product page: 400k buyers x ~5 page loads / 60 s  ~= 33k RPS
  Cache hit rate target 98% -> DB reads ~ 670 RPS (at 90%: 3.3k RPS -> too much for one pod)
  Checkout attempts: capped by admission at 300 checkouts/s for this shop

Design
  Pre-warm product, collection and page caches at 11:50; serve stale for up to 5 s during rebuilds
  Inventory: atomic conditional decrement on a single row; at 300/s with ~5 ms per update, fine
  Admission: waiting room in front of checkout, token bucket 300/s, burst 600; queue position shown to buyers
  Neighbours: per-shop limit on pod DB connections (max 30% of pool); circuit breaker on payments call
  Async: order confirmation email, webhooks to apps, analytics -> background queues (separate low-priority queue)
  Degrade order: hide recommendations -> delay non-critical webhooks -> queue longer

Outcome
  5,000 pairs sold in ~17 s of checkout capacity; no oversell; other shops on the pod saw no p99 change.
```

## Common Misconceptions
- "Sharding solves hot spots." It isolates tenants; one hot tenant still lands on one shard and needs its own protection.
- "More app servers fix a flash sale." The bottleneck is usually the database row, connection pool or a downstream dependency.
- "A queue makes it slower for buyers." A fair queue with predictable admission is faster and kinder than timeouts and retries.
- "Caching is free." Invalidation at the start of a sale can cause a stampede; plan for it.
- "Background jobs are fire-and-forget." Without idempotency and back-pressure, a backlog turns into duplicate emails or webhooks and hours of delay.

## Socratic Check
1. A hot shop's sale is driving its pod's database CPU to 95%, and other shops on that pod are seeing slow admin pages. List two immediate and one longer-term action.
<details><summary>Answer</summary>Immediate: tighten admission or per-shop rate limits for the hot shop's checkout and storefront misses; shed or delay non-critical work (webhooks, analytics, recommendations) for that shop. Longer term: per-shop resource limits by default, better cache coverage for its hottest pages, and if the shop is persistently large, move it to a less crowded pod (rebalancing).</details>

2. Your product page cache hit rate during normal traffic is 97%. A merchant updates prices on every product at the moment the sale starts. What happens and how do you design for it?
<details><summary>Answer</summary>The update invalidates the hottest keys exactly when traffic peaks, so many requests miss at once and rebuild the same entries (a stampede), pushing database reads up many times. Mitigate with request coalescing, serve-stale-while-revalidate, scheduled price changes applied and caches pre-warmed just before the start, and per-shop limits on cache-miss work.</details>

---

## Quick Summary
- Shard by shop into isolated pods to bound blast radius; plan for routing and rebalancing.
- Sharding does not spread one hot shop: use per-shop limits, circuit breakers and fair admission.
- Handle inventory contention with atomic conditional updates or reservations, never read-then-write.
- Cache read-heavy storefront data, plan invalidation and stampedes, and pre-warm for known launches.
- Keep checkout's synchronous path minimal; queue the rest with idempotent jobs and back-pressure.

## Next Steps
- Practise: `/learn:practice Designing for Flash-Sale Scale`
- Quiz: `/learn:quiz Designing for Flash-Sale Scale`
