# Background Jobs & Data Migrations — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L5 → L6: Senior Developer, Owning Projects → Background Jobs & Data Migrations
> **Level:** intermediate

---

## Positioning
At L5 you write a job or a migration that works on your machine and in review. At L6 you own work that changes production data for millions of shops while the application keeps serving traffic and deploying many times a day. That means jobs that are safe to run twice, backfills that can be paused, resumed and throttled, and schema changes sequenced so old and new code can run side by side. Shopify has open-sourced several tools in this space (job-iteration for interruptible, resumable jobs, maintenance_tasks for running data migrations from an admin UI, and its fork of LHM for online MySQL schema changes), which reflects how central these patterns are in a large Rails monolith.

## Core Mechanism

### 1. Idempotent jobs
- **Assume at-least-once delivery.** Job systems (Active Job on top of a queue backend) retry on failure and can run a job twice after a crash, a deploy or a timeout. Design every job so running it again has the same effect as running it once.
- **Use idempotency keys for external effects.** Charging a card, sending an email, calling a partner API: record a key (for example `refund:#{refund_id}`) in the database with a unique index before or atomically with the effect, and pass it to providers that support idempotency keys.
- **Make state transitions conditional.** `UPDATE orders SET status = 'fulfilled' WHERE id = ? AND status = 'paid'` succeeds once; the retry is a no-op. Check the affected row count.
- **Pass ids, not objects.** Enqueue record ids and reload in `perform`. The record may have changed or been deleted; handle that explicitly instead of crashing in a retry loop.
- **Keep jobs small and bounded.** A job should finish in seconds to a few minutes. Long jobs are killed by deploys and restarts; break work into batches or make the job resumable with a cursor.
- **Retries with care.** Exponential backoff with jitter, a maximum attempt count, and a dead-letter path with alerting. Distinguish permanent errors (record gone, validation) from transient ones (timeouts, lock waits).

### 2. Backfills
- **Iterate with a cursor, not OFFSET.** Walk the table by primary key: `WHERE id > last_id ORDER BY id LIMIT 1000`. OFFSET gets slower as you go and skips or repeats rows when data changes.
- **Make it resumable.** Persist the cursor after each batch (job-iteration and maintenance_tasks do this) so a deploy, crash or pause resumes where it left off rather than starting over.
- **Throttle on health.** Small batches, a pause between them, and back off when replica lag, database load or queue latency rises. A backfill must never be the cause of a checkout slowdown.
- **Idempotent per row.** Write `SET new_col = computed WHERE id IN (...) AND new_col IS NULL` or compute deterministically, so re-running a batch is harmless.
- **Scope by shop and pod.** In a sharded system a backfill runs per pod, often per shop, which lets you start with a few test shops, measure, and then widen.
- **Verify.** Count rows still needing work, sample-compare old and new values, and only then switch reads.

### 3. Zero-downtime schema changes
- **During a deploy, old and new code run at once.** Any migration must be compatible with both. That rules out renaming or dropping a column that running code still uses.
- **Expand, migrate, contract.** (1) Add the new column or table, nullable or with a safe default. (2) Deploy code that writes both old and new. (3) Backfill. (4) Switch reads to new (behind a flag if risky). (5) Stop writing old. (6) Tell the ORM to ignore the old column (`self.ignored_columns`), deploy, and only then drop it.
- **Large tables need online tools.** On MySQL, `ALTER TABLE` on a big table can lock or take hours; online schema change tools (LHM, gh-ost, pt-online-schema-change) copy the table in the background and swap it. Indexes on large tables also need care.
- **Keep migrations separate from behaviour.** A migration PR changes only schema; a code PR changes behaviour. That way either can be reverted alone.
- **Know what is not reversible.** Dropping a column or overwriting data cannot be rolled back by redeploying old code. Take extra care, and keep backups or the old data until you are confident.

### Data change checklist
Job safe to run twice; external effects keyed; cursor-based, resumable, throttled backfill; schema change additive first; reads switched only after verification; old column ignored before drop; monitoring for job failures, queue latency and replica lag.

## Analogy
Renovating a busy shop while it stays open: you build the new counter next to the old one (expand), have staff record sales at both for a while (dual write), move the old records over a shelf at a time after closing each evening (backfill), switch customers to the new counter (switch reads), and only then remove the old counter (contract). Every staff member must be able to do their job no matter which day of the renovation it is.

What it does NOT cover: renovators rarely have the same task done twice by accident. In job systems, duplicates are normal, so every step must tolerate being repeated.

## Worked Example
Goal: replace `orders.note` (free text, sometimes containing gift messages) with a structured `orders.gift_message` column and stop parsing notes.

```text
PR1 migration   add_column :orders, :gift_message, :text, null: true          (online tool on large tables)
PR2 code        write gift_message on create/update; keep writing note as before
PR3 task        backfill (per pod, cursor by id, batches of 1,000, pause when replica lag > 1 s)
                  UPDATE orders SET gift_message = ?
                  WHERE id = ? AND gift_message IS NULL                          -- idempotent per row
                cursor persisted after each batch; resumable after deploys
PR4 code        read gift_message behind flag :structured_gift_message, rollout by shop
                verify: rows with note LIKE '%gift%' AND gift_message IS NULL -> 0; sample diff 1,000 orders
PR5 code        stop parsing note for gift messages; keep note column (still used for other notes)

Job fix found in review
  SendGiftMessageEmailJob.perform(order_id)
    -> claim key "gift_email:#{order_id}" via INSERT into sent_notifications (unique index)
    -> if insert conflicts: return (already sent)
    -> send email
```

Without the claim key, a retry after a timeout sends the buyer's gift message twice, which is exactly the kind of bug merchants notice.

## Common Misconceptions
- "The queue guarantees exactly-once." Practically all job systems are at-least-once; exactly-once effect comes from idempotency.
- "OFFSET pagination is fine for a backfill." It degrades with table size and skips or repeats rows when data changes; use a key cursor.
- "Renaming a column is one migration." With continuous deployment it is a multi-step expand/contract sequence.
- "If the backfill is slow, use bigger batches." Bigger batches increase lock time and replica lag; throttle on health instead.
- "A migration can always be rolled back." Dropping columns or overwriting data is one-way; plan so you never need to.

## Socratic Check
1. A job charges a customer, then updates the order status, and times out between the two steps. The queue retries it. What happens, and how do you fix it?
<details><summary>Answer</summary>The retry charges again because nothing records that the charge happened. Fix with an idempotency key stored before or atomically with the charge (and passed to the payment provider if supported), and a conditional status update; on retry, the job finds the existing charge record and only completes the missing step.</details>

2. Halfway through a backfill of 200 million rows, a deploy restarts all workers. With your design, what happens next?
<details><summary>Answer</summary>The job resumes from the persisted cursor (last processed id) rather than from the start, and because each row update is conditional or deterministic, re-processing the last partial batch is harmless. If it had used OFFSET or kept the cursor only in memory, it would restart or skip rows.</details>

---

## Quick Summary
- Jobs are delivered at least once; make effects idempotent with keys and conditional updates.
- Pass ids, keep jobs bounded, retry with backoff, and send permanent failures to a dead-letter path with alerts.
- Backfill with a primary-key cursor, persist progress, throttle on database health and keep per-row updates idempotent.
- Change schema with expand, migrate, contract so old and new code can run together.
- Separate migrations from behaviour, use online tools for big tables, and treat drops as irreversible.

## Next Steps
- Practise: `/learn:practice Background Jobs & Data Migrations`
- Quiz: `/learn:quiz Background Jobs & Data Migrations`
