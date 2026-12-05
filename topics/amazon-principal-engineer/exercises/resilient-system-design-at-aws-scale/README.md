# Resilient System Design at AWS Scale — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
You lead the design review for a multi-tenant "document conversion" service (customers upload files; workers convert them to PDF). It runs in one Region across three Availability Zones. Facts:

- Peak load is 9,000 conversions per second; each worker host handles 300 per second at target utilisation.
- About 20,000 tenants; the largest tenant sends 6% of traffic.
- Last quarter a single tenant uploaded malformed files that crashed the conversion library, and because every tenant is served by the whole fleet, the outage hit everyone.
- The service autoscales on CPU and currently runs each AZ at about 75% utilisation.
- Workers fetch per-tenant conversion settings from a configuration service on every request.

## Your task
- [ ] Open `starter.py` and implement `combinations`, `full_overlap_probability`, `statically_stable_hosts` and `TokenBucket.allow` so the self-checks pass (`python3 starter.py`).
- [ ] Choose a shuffle-shard size k for a fleet of n hosts (use your static-stability host count) and show the probability that another tenant shares a poison tenant's exact shard.
- [ ] Explain whether the current 75% utilisation is statically stable to AZ loss, and give the host count you would run instead (with 15% growth margin).
- [ ] Identify the hidden dependency that breaks static stability and redesign it.
- [ ] Propose per-tenant limits (rate and burst) and what happens when the largest tenant exceeds them; specify client retry behaviour.
- [ ] Say when you would move from shuffle sharding to cells, and what the router must guarantee.

## Hints
<details><summary>Hint 1</summary>Static stability: the surviving AZs must carry peak × (1 + margin) with no scaling. Round up per AZ so the fleet is spread evenly.</details>
<details><summary>Hint 2</summary>A configuration fetch on every request is a data-plane dependency on another service. What if workers kept a locally cached copy, refreshed in the background, and kept using the last known good version?</details>

## What good looks like
- All self-checks pass; the numbers in your write-up match the code.
- Shuffle-shard size balances isolation (larger C(n,k)) against per-tenant capacity and warm caches; the 6% tenant fits within its shard's capacity or gets a dedicated allocation.
- Static-stability math is shown step by step, and autoscaling is a supplement rather than the plan.
- The configuration dependency is removed from the request path (cached, pushed, last-known-good).
- Throttling returns a fast 429 before expensive work; clients use exponential backoff with jitter and a retry budget.
- Cells are justified by deployment blast radius and include a simple, highly available router.

## When you're done
Run `/learn:practice Resilient System Design at AWS Scale` in Claude Code and paste or point to your answer for feedback.
