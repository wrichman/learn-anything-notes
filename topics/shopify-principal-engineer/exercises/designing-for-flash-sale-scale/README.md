# Designing for Flash-Sale Scale — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
You own the design for a new "limited drop" feature: merchants can schedule a product release at an exact time, and buyers who arrive early see a countdown. A large merchant plans a drop of 20,000 units and expects about 600,000 visitors in the first two minutes. Their shop lives on a pod shared with many other shops. Checkout for one shop can sustainably complete about 400 orders per second on that pod. The storefront page cache normally hits 96% of the time.

## Your task
- [ ] Open `starter.py` and implement `db_reads_per_sec`, `TokenBucket.allow` and `place_shops` so the self-checks pass (`python3 starter.py`).
- [ ] Write the load model for the first two minutes: storefront RPS, database reads at 96% and at 99% hit rate, and checkout admissions per second.
- [ ] Choose an inventory strategy for 20,000 units and explain why it cannot oversell.
- [ ] Design admission control: token-bucket rate and burst, what buyers see, and how you stop refresh-storms from bypassing it.
- [ ] List what runs synchronously in checkout and what moves to background queues, and your degradation order.
- [ ] Explain how you protect the other shops on the same pod.

## Hints
<details><summary>Hint 1</summary>A token bucket holds up to `capacity` tokens and refills at `rate` per second. Each admitted request spends one token. Compute refill from elapsed time since the last call, cap at capacity, then decide.</details>
<details><summary>Hint 2</summary>For pod placement, a simple greedy works well: sort shops by expected load, largest first, and put each on the currently least-loaded pod.</details>

## What good looks like
- Self-checks pass; the code is simple and deterministic.
- Load math is shown step by step, and the effect of cache hit rate on database load is explicit.
- Inventory uses an atomic conditional update or reservations with expiry; read-then-write is rejected with a reason.
- Admission control is sized from checkout capacity, has a burst, and tolerates retries (queue position tied to a session/token, not to each request).
- Synchronous path is minimal; emails, webhooks and analytics are queued with idempotent jobs.
- Neighbour protection includes per-shop limits, circuit breakers and a degradation order; cache pre-warming and stampede protection are mentioned.

## When you're done
Run `/learn:practice Designing for Flash-Sale Scale` in Claude Code and paste or point to your answer for feedback.
