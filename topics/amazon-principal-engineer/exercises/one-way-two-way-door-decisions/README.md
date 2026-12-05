# One-Way & Two-Way Door Decisions — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Scenario · **Time:** ~50 min

## Scenario
You are the principal engineer for a payments organization. This week's decision queue includes:

1. Switch the internal logging library used by one service.
2. Change the partition key of the ledger table (2 billion rows) from `accountId` to `accountId + month`.
3. Publish a new public SDK method signature for refunds that partners will integrate against.
4. Run a two-week experiment where one team does code review asynchronously only.
5. Delete 18 months of raw request logs to cut storage cost.
6. Sign a three-year committed-spend agreement for a managed database to get a discount.
7. Change the default retry count in the internal payments client from 3 to 5.

Separately, a senior engineer strongly disagrees with the team's decision on item 2. The team lead wants to proceed this quarter.

## Your task
- [ ] Classify each item as one-way or two-way door, with the reversal cost and who bears it. Note any that are "hidden" one-way doors.
- [ ] For at least three one-way items, propose a concrete mechanism that converts most of the decision into a two-way door.
- [ ] For each item, say who should decide and how much review is appropriate.
- [ ] Write a one-page decision record for item 2, including options, the dissent, the mitigations agreed, and revisit triggers.
- [ ] Write the short message you would send the dissenting senior engineer, either asking them to commit or explaining why the decision is being reopened.

## Hints
<details><summary>Hint 1</summary>Item 7 looks small but changes load on downstream services during incidents. Item 5 is easy to do and impossible to undo. Item 3 binds external code.</details>
<details><summary>Hint 2</summary>For item 2, think dual-write, backfill, shadow reads and per-cell cutover; only decommissioning the old layout is truly one-way.</details>

## What good looks like
- Classifications are based on cost and time to reverse, not size or effort.
- Reversibility mechanisms are specific (flags, versioning, dual-write, pilot, archive before delete).
- Two-way doors are delegated to owners with light review; one-way doors get wider review.
- The decision record captures dissent respectfully, with measurable revisit triggers.
- The message to the dissenter respects their concern, records it, and is clear about the expectation to commit (or about what new evidence reopened the decision).

## When you're done
Run `/learn:practice One-Way & Two-Way Door Decisions` in Claude Code and paste or point to your answer for feedback.
