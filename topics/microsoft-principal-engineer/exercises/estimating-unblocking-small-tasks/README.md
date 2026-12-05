# Estimating & Unblocking Small Tasks — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~30 min

## Scenario
In sprint planning your lead assigns you a work item: *"Export audit events for a subscription to a customer-owned storage account, as a daily job."* The partner PM wants it in the next release, which is about three weeks away. You know the audit-events table, but you've never used the team's job scheduler, and writing to a customer's storage account requires going through a managed identity flow owned by another team.

On day 3, you discover the identity team's library doesn't support the storage permission you need. Their documentation is silent, and your question in their channel has had no answer for 24 hours.

## Your task
- [ ] Write the definition of done for the work item (4-6 bullets).
- [ ] Break the work into tasks of roughly half a day to two days, each with an estimate range, and mark which ones are unknowns that need a timeboxed spike.
- [ ] Give an overall estimate as a range, with the assumptions it depends on.
- [ ] Write the day-3 messages: (a) a follow-up help request to the identity team, and (b) a status update to your lead covering progress, the blocker, impact on the date and what you need.
- [ ] Say what you'll work on while you wait for the identity team.

## Hints
<details><summary>Hint 1</summary>Include the invisible work: learning the scheduler, tests, review rounds, ring rollout and bake time, telemetry, a runbook entry for the job's failures, and the cross-team dependency.</details>
<details><summary>Hint 2</summary>A good help request has context, what you tried, evidence, a hypothesis and a specific ask. A good escalation names who needs to do what by when, and what happens to the date if they don't.</details>

## What good looks like
- "Done" goes beyond merged code: tested, telemetry, rolled out (or flag state stated), documented.
- Tasks are small enough to estimate and each maps to a reviewable PR; unknowns are spiked, not guessed.
- The estimate is a range with explicit assumptions, not a single padded number.
- The help request could be answered without a follow-up question.
- The status update raises the risk to the date now, with a concrete ask, rather than waiting for the deadline.
- There's a sensible parallel plan so the blocker doesn't stall all progress.

## When you're done
Run `/learn:practice Estimating & Unblocking Small Tasks` in Claude Code and paste or point to your answer for feedback.
