# Architecture Across Services — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~60 min

## Scenario
Your team owns a tenant-settings service backed by a single SQL database. A separate billing job (owned by another team) reads your tables directly, and a reporting tool owned by a third team does the same nightly. You need to move to a partitioned store to handle 10x growth, with zero customer-facing downtime, and you want to stop other teams reading your storage directly. Rollouts follow safe deployment (rings, then region by region, with bake time).

## Your task
- [ ] Open `starter.py` and complete the three TODOs (idempotent dual-write, checkpointed backfill, shadow read and read flip) until `python3 starter.py` prints `ALL PASS`.
- [ ] Write the boundary section of the design doc: who becomes the single writer, what API or event replaces the direct reads, how it is versioned, and how you will know (telemetry) when no one reads the old tables.
- [ ] Write the phased migration plan (expand → contract) with a feature flag, an exit criterion and a rollback action for every phase.
- [ ] List the three biggest risks (for example ordering, long-tail callers, backfill load) and the mitigation for each.

## Hints
<details><summary>Hint 1</summary>Compare versions, not timestamps, before every write, in both the live path and the backfill. That one rule makes retries, reordering and backfill races safe.</details>
<details><summary>Hint 2</summary>For each phase, ask: "If I turn this flag off right now, is every record written so far still readable by the old path?" If not, the phase is not reversible and needs to be split.</details>

## What good looks like
- All self-checks pass, and the secondary-store failure never fails a customer request while the old store is the source of truth.
- The boundary has one writer per dataset and a versioned contract; partner teams get a migration window and telemetry proves zero old-path reads before access is revoked.
- Each phase is independently deployable, has a measurable exit criterion (for example a mismatch rate over N days) and a rollback that is a flag flip.
- Schema and code changes are never coupled in one deployment.
- Contract (removing the old path and data) is planned with dates, not left open.
- Backfill is throttled, resumable and paused automatically when latency SLOs are at risk.

## When you're done
Run `/learn:practice Architecture Across Services` in Claude Code and paste or point to your answer for feedback.
