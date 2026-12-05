# Reliability & Peak-Season Readiness — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
You are the staff developer for the team that owns the checkout-completion path (the requests that turn a cart into an order). Peak season is eleven weeks away. You have:

- Last year's busiest minute: 40,000 requests/s on this path.
- Business forecast: 30% growth. Your team uses a 1.5x safety factor for flash-sale spikes.
- Measured ceilings per tier: web workers 150,000 req/s, background jobs 95,000 req/s, database primary writes 70,000 req/s (fleet-wide), cache 400,000 req/s, payment-gateway quota 85,000 req/s.
- The hottest database shard took 18% of writes at last peak; one shard's write ceiling is 12,000 req/s.
- A stepped load test from last week (SLO: p99 < 300 ms, error rate < 1%): see the `results` data in `starter.py`.

## Your task
- [ ] Open `starter.py` and implement `peak_target`, `binding_constraint` and `sustained_capacity` so the self-checks pass (`python3 starter.py`).
- [ ] Using the results, write the gap analysis: target vs fleet-wide binding constraint, target vs hottest-shard ceiling, target vs load-tested sustained capacity.
- [ ] List three fixes or levers that close the gaps (before peak) and two degradation levers (during peak), each with an owner role and a deadline relative to the change freeze.
- [ ] Design one game day: the failure injected, the hypothesis, what you measure, abort criteria, and how findings get tracked.
- [ ] Write a five-line readiness summary you would post for leadership: status, top risks, asks.

## Hints
<details><summary>Hint 1</summary>Target = 40,000 × 1.3 × 1.5. Then compare it to the minimum tier ceiling, and compare (target × 0.18) to a single shard's ceiling.</details>
<details><summary>Hint 2</summary>Sustained capacity is the highest step meeting *both* the latency and error SLOs, not the last step before errors spike.</details>

## What good looks like
- Capacity math is shown step by step and checks both fleet-wide and per-shard limits.
- Load-test capacity is reported against SLOs; the gap to target is explicit.
- Fixes target the binding constraint (for example, reduce writes per order, move non-critical writes to async jobs, isolate hot shops) and are scheduled before the freeze.
- Degradation levers are concrete (per-shop throttling, deferring non-critical webhooks, disabling an expensive feature by flag) and have been tested.
- The game day has a falsifiable hypothesis, safety controls and tracked follow-ups.
- The leadership summary is short, quantified and names asks.

## When you're done
Run `/learn:practice Reliability & Peak-Season Readiness` in Claude Code and paste or point to your answer for feedback.
