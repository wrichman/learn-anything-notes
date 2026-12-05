# System Design at Service Scale — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~45 min

## Scenario
You own the design for a new "device telemetry ingestion" API in an Azure service. Devices post small heartbeat records; customers query the latest status per device and the last 24 hours of history per device. Product expects 2 million devices at launch, each sending a heartbeat every 60 seconds, growing 2x within 18 months. Traffic has a diurnal peak factor of about 1.8x. The service runs in three availability zones, and the API must keep working if one zone is lost. A largest customer owns roughly 20% of devices.

## Your task
- [ ] Open `starter.py` and implement `peak_rps`, `instances_needed` and `pick_partition_key` so the self-checks pass (`python3 starter.py`).
- [ ] Write the access-pattern table (operation, read/write, peak rate, latency target, consistency needed) for: ingest heartbeat, get latest status, get 24h history, list devices for customer.
- [ ] Propose a data model and partition key, and explain why you rejected `customerId` alone.
- [ ] State the consistency level for each operation and what the API does if the store is throttling.
- [ ] Write the capacity section: ingest RPS at peak in 18 months, instance count across three zones assuming one instance handles 1,500 RPS at target utilization, and the alert threshold you would set.

## Hints
<details><summary>Hint 1</summary>2M devices / 60 s = ~33k RPS average. Multiply by peak factor and growth before sizing; then size so two zones can carry all of it.</details>
<details><summary>Hint 2</summary>The "latest status" and "24h history" reads have very different shapes. Consider one record per device for latest (upsert) and a time-bucketed history keyed by device, with TTL to bound size.</details>

## What good looks like
- Every operation has a rate, a latency target and a named consistency level.
- Partition key has high cardinality and avoids the 20% customer becoming a hot partition; tradeoff for "list devices for customer" (fan-out or secondary view) is stated.
- Capacity math is shown step by step and survives one zone loss.
- History data is bounded (TTL or retention) and the record schema can evolve.
- Degradation under throttling is explicit (e.g. accept and buffer ingest, serve stale latest status).
- At least one alternative is considered and rejected with a reason.

## When you're done
Run `/learn:practice System Design at Service Scale` in Claude Code and paste or point to your answer for feedback.
