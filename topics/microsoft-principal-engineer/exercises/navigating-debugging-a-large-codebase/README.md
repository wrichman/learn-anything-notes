# Navigating & Debugging a Large Codebase — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~45 min

## Scenario
You joined a resource-provider team three weeks ago. A support ticket escalated through ICM says customers see intermittent `409 Conflict` errors when updating tags on their resources, starting "sometime this week". Nobody on the team has looked yet; your lead asks you to take it. Build 1.42 rolled out this week and, according to its release notes, shortened the interval of a background reconciliation job.

Open `starter.py`. It contains a tiny slice of the service (the store, the tag-update handler, the reconciliation job), a sample of request telemetry, and self-checks. Run it with `python3 starter.py`.

## Your task
- [ ] **TODO 1:** Implement `conflict_rate_by_build` so you can show, with data, whether the 409 rate changed between builds (the code version of a KQL `summarize ... by BuildVersion`).
- [ ] **TODO 2:** Write `repro_interleaving()`: a deterministic repro of the race between the client's read-modify-write and the reconciliation job. Confirm it returns `True` before you fix anything.
- [ ] **TODO 3:** Fix the root cause in `reconcile()` without weakening optimistic concurrency. All five checks should print PASS.
- [ ] Write a 5-8 line bug note for the ICM/work item: symptom, evidence (rates by build), root cause, fix, test, and what you'd monitor after deploying.

## Hints
<details><summary>Hint 1</summary>Before reading code, ask "what changed?" The telemetry and the release note together point at one component. Your repro should run the suspect component between the client's GET and PUT.</details>
<details><summary>Hint 2</summary>Look at what `reconcile()` writes when the SKU already matches. Every `put` mints a new ETag, even if the data is identical. What should a reconciler do when there's nothing to reconcile?</details>

## What good looks like
- The conflict-rate numbers clearly show the jump on 1.42, and the note cites them.
- The repro is deterministic (no sleeps, no threads) and fails before the fix, passes after.
- The fix targets the root cause (no-op writes) rather than the symptom (catching 409, removing `if_match`, or retrying blindly).
- Real SKU changes are still applied and stale ETags still raise `ConflictError`.
- The bug note is understandable by someone who has never seen the code, and names a post-deploy signal (409 rate on `PutResourceTags` back to baseline).

## When you're done
Run `/learn:practice Navigating & Debugging a Large Codebase` in Claude Code and paste or point to your answer for feedback.
