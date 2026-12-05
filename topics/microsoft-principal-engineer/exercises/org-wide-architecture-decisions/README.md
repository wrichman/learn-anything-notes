# Org-Wide Architecture Decisions — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~50 min

## Scenario
Your org of about 120 engineers runs six services that each implement their own background-job and retry logic. A Sev1 last month was caused by a retry storm in one service that cascaded into a shared database. Leadership wants a standard. Three options are on the table:
- **A.** Build an org-owned job framework library plus a small orchestration service.
- **B.** Adopt an existing first-party Azure messaging/orchestration platform, which meets most requirements but lacks per-tenant priority queues.
- **C.** Adopt a popular open-source workflow engine and host it yourselves.

You have been asked to run the architecture review and write the decision record.

## Your task
- [ ] Classify the decision (reversibility, blast radius) and justify why it needs an org-level review.
- [ ] Write the **decision criteria** (5-7) you will ask reviewers to agree to before options are discussed.
- [ ] Compare A, B and C in a short table against those criteria, including lifetime cost of ownership.
- [ ] Write the **ADR**: context, decision, consequences, migration plan with deprecation dates, and revisit triggers.
- [ ] Name who decides, who is consulted and who is informed.

## Hints
<details><summary>Hint 1</summary>For option C, think about who patches the engine, who carries on-call, supply-chain and licensing review, and whether it is available in every cloud you must ship to.</details>
<details><summary>Hint 2</summary>The Sev1 was a retry storm. Which criterion captures that failure mode directly (e.g. built-in backoff, jitter, circuit breaking, load shedding)?</details>

## What good looks like
- Criteria are agreed before options are scored, and include operability and compliance, not only features.
- Comparison uses lifetime TCO (on-call, patching, upgrades), not just build effort.
- The fit gap in option B is addressed concretely (adapter, upstream contribution, or accepted limitation).
- The ADR names a single decider and includes revisit conditions.
- Migration plan has owners and dates for retiring the bespoke implementations.

## When you're done
Run `/learn:practice Org-Wide Architecture Decisions` in Claude Code and paste or point to your answer for feedback.
