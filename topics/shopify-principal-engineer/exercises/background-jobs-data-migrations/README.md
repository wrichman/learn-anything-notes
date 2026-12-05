# Background Jobs & Data Migrations — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
Your team is replacing the free-text `customers.tags` string (comma-separated, for example `"vip, wholesale"`) with a proper `customer_tags` join table, so merchants can filter and segment customers reliably. The `customers` table holds around 900 million rows across all pods. The application deploys many times a day. There is also an existing job, `SyncCustomerToEmailAppJob`, that sends tag changes to a third-party email app through a webhook; it has caused duplicate syncs after retries in the past.

## Your task
- [ ] Open `starter.mjs` and implement `runOnce`, `nextBatch` and `isSafeMigration` so the self-checks pass (`node starter.mjs`).
- [ ] Write the full expand / migrate / contract sequence as a numbered list of PRs. For each, say what it changes and why it is safe while old and new code run together.
- [ ] Design the backfill: iteration strategy, batch size, how progress is persisted, throttling signals, how you start with a few shops, and how you verify completion.
- [ ] Rewrite `SyncCustomerToEmailAppJob` in pseudocode so retries never send a duplicate sync for the same tag change.
- [ ] State which steps are irreversible and what you will do before taking them.

## Hints
<details><summary>Hint 1</summary>A cursor batch is "ids strictly greater than the cursor, in ascending order, up to the batch size". The new cursor is the last id in the batch; when nothing is left, return a null cursor.</details>
<details><summary>Hint 2</summary>For the job, give each tag change a stable id (for example a row in a changes table) and claim it with a unique key before calling the webhook. The receiving app may also accept an idempotency key.</details>

## What good looks like
- Self-checks pass; batching never skips or repeats ids, and the migration classifier matches the rules.
- PR sequence is expand (new table), dual-write, backfill, switch reads behind a flag, stop writing the old column, ignore it, then drop it later.
- Backfill uses a primary-key cursor, persisted progress, small batches, throttling on replica lag or load, per-pod/per-shop rollout and a verification query.
- Job uses an idempotency key with a unique constraint, handles missing records, and distinguishes transient from permanent errors.
- Irreversible steps (dropping the column, deleting old data) are named, delayed and preceded by verification and a backup or retention period.

## When you're done
Run `/learn:practice Background Jobs & Data Migrations` in Claude Code and paste or point to your answer for feedback.
