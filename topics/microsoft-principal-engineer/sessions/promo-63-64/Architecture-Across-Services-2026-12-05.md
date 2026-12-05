# Architecture Across Services — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 63 → 64: Leading Across Teams → Architecture Across Services
> **Level:** intermediate

---

## Positioning
At 63 you own the design of a service; the step to 64 (Principal) expects you to shape how several services, often owned by different teams, fit together and evolve without breaking customers. The visible evidence is cross-team designs you authored or arbitrated, and large migrations that shipped with no customer-facing downtime.

## Core Mechanism

### 1. Drawing service boundaries
A boundary is a promise: one team owns this data, this API and this on-call rotation. Good boundaries minimise how often two teams must change and deploy together.

- **Own data, not tables.** Each service is the single writer for its data. Other services read via its API, events or a published read model, never by querying its storage directly. Shared databases are the most common hidden coupling.
- **Align with ownership (Conway's law).** If two components always change together, they probably belong to one team. If one team's service has two unrelated on-call populations, it may need splitting.
- **Split by rate of change and failure domain.** Separate the control plane (configuration, provisioning, low QPS, strong consistency) from the data plane (high QPS, must keep working when the control plane is down). Azure services typically follow this pattern so a control-plane outage does not take down running workloads.
- **Prefer coarse, stable contracts.** A chatty boundary (10 calls per user request) means latency and availability multiply. Each synchronous dependency at 99.9% caps you; three in series give roughly 99.7%.
- **Choose sync vs async deliberately.** Synchronous calls for answers the user is waiting for; events/queues for side effects. Async boundaries need idempotent consumers, retry with backoff, and a dead-letter path.
- **Version the contract.** Additive changes only on an existing version; breaking changes get a new version with a published deprecation window. Track who calls which version through telemetry before you remove anything.
- **Watch for the wrong-boundary smells:** distributed transactions across services, lockstep deployments, one team blocked on another's release train, or every incident needing two teams on the bridge.

### 2. Migrations without downtime
Most principal-level architecture work is migration: new store, new region topology, splitting a monolith, moving to a new identity or messaging platform. The core technique is **expand / migrate / contract** (also called parallel change):

1. **Expand.** Add the new path alongside the old. Schema changes are additive (new nullable columns, new tables); code can read both formats. Nothing is removed.
2. **Dual-write.** Writes go to the old store (source of truth) and the new store. Make writes idempotent and record a version or timestamp so retries and reordering are safe.
3. **Backfill.** Copy historical data in throttled batches with checkpoints, so the job can resume and does not starve live traffic.
4. **Verify.** Shadow-read: read both, return the old result, log mismatches. Drive the mismatch rate to zero (or explain each remaining class) before going further.
5. **Flip reads** gradually behind a feature flag, following safe deployment practice: one ring or region at a time, with bake time and automatic rollback on health signals.
6. **Flip the source of truth** to the new store. Keep writing to the old one for a while so rollback stays a flag flip, not a data recovery.
7. **Contract.** Stop old writes, remove old code, then drop old data after a retention window.

Rules that keep this safe:
- **Every step is independently deployable and reversible.** If a step can only be undone with a restore, split it.
- **Never ship a code change and its incompatible schema change in the same deployment.** Rolling deployments mean old and new binaries run together; both must work against the schema.
- **Define exit criteria per phase** (mismatch rate, latency, error budget) and write them in the design doc before starting.
- **Plan the long tail.** The last 5% of callers (internal tools, old SDKs, one big customer) usually takes as long as the first 95%. Find them with telemetry early.

## Analogy
Replacing a bridge on a busy road: you build the new bridge beside the old one, route one lane across it, watch it under load, move the rest of the traffic, and only then demolish the old bridge. You never close the road.

What it does not cover: real bridges carry no state. In software, both bridges must also agree on every record that crossed them, which is why dual-write, backfill and verification exist.

## Worked Example
A Storage-adjacent metadata service stores tenant settings in a single SQL database shared with a billing job. The team wants to move to a partitioned store (for example Cosmos DB) to scale, and to stop billing reading its tables directly.

Design-doc excerpt (migration plan):

```text
Boundary change
  - Settings service becomes sole writer. Billing reads via new GetSettingsBatch API
    (v1, additive) instead of direct SQL. Billing migrates first; we revoke its SQL
    login only after 14 days of zero direct reads in telemetry.

Phases (each gated, each reversible by flag)
  P1 Expand    : new store provisioned; DAL can read/write both. Flag: write_new=off
  P2 Dual-write: write_new=on, ring 0 -> ring 3 over 2 weeks. Old store = source of truth.
  P3 Backfill  : throttled 500 tenants/batch, checkpointed, paused if p99 > SLO.
  P4 Verify    : shadow_read=on. Exit: mismatch rate < 0.001% for 7 days, every
                 mismatch class root-caused.
  P5 Read flip : read_new=on per region, 48h bake, auto-rollback on error-rate alert.
  P6 SoT flip  : new store authoritative; old store still written (rollback path).
  P7 Contract  : stop old writes after 30 days; drop tables after retention window.

Risks: clock skew in last-writer-wins -> use per-record version number, not timestamps.
```

The shadow-read comparison logged as a mismatch metric, queried in Kusto:

```kusto
SettingsShadowRead
| where Timestamp > ago(1d)
| summarize total = count(), mismatches = countif(OldHash != NewHash) by Region
| extend mismatchRate = todouble(mismatches) / total
| order by mismatchRate desc
```

## Common Misconceptions
- **"Microservices are the goal."** Smaller is not better by itself; a boundary is right when it reduces coordination. Too many small services add latency, failure modes and on-call load.
- **"Dual-write means writing both in a transaction."** There is usually no distributed transaction. You rely on idempotent writes, versioning and verification to reconcile.
- **"A feature flag makes it reversible."** Only if the data written during the new phase is still readable by the old path.
- **"Migration is done when reads flip."** Contract is part of the job; leaving dual paths forever doubles cost and confuses future engineers.
- **"Sharing a database is fine if it is read-only."** Read-only consumers still freeze your schema and can hurt your performance.

## Socratic Check
1. Your team wants to rename a column used by two other services. Why can't you do it in one deployment, and what sequence would you use?
<details><summary>Answer</summary>During a rolling deployment old and new binaries run together, and other teams' services deploy on their own schedule. Add the new column, dual-write both, backfill, move every reader (yours and theirs, confirmed by telemetry) to the new column, stop writing the old one, then drop it. Better still, stop them reading your storage directly and expose an API.</details>

2. Shadow reads show a 0.02% mismatch rate that is stable. Is it safe to flip reads?
<details><summary>Answer</summary>Not yet. A stable mismatch rate means a systematic bug (for example, ordering, encoding, or a field the backfill missed). Classify the mismatches and root-cause each class; flip only when every class is fixed or explicitly accepted with the owners' agreement.</details>

---

## Quick Summary
- A service boundary is an ownership promise: single writer per dataset, stable versioned contracts, separate failure domains.
- Judge a boundary by how often teams must coordinate changes and deployments.
- Use expand → dual-write → backfill → verify → flip reads → flip source of truth → contract.
- Every phase is independently deployable, reversible and gated by written exit criteria.
- Find the long tail of callers with telemetry early; contract is part of the work.

## Next Steps
- Practise: `/learn:practice Architecture Across Services`
- Quiz: `/learn:quiz Architecture Across Services`
