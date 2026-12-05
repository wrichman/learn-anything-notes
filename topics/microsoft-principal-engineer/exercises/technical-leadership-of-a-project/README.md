# Technical Leadership of a Project — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
You have just been named tech lead for "regional data residency" in a multi-tenant Azure service: customers in the EU must be able to pin their data and processing to EU regions. You have 10 weeks and four engineers: two senior peers who know the storage layer, one SDE II new to the team, and one engineer shared 50% with another project. Dependencies: the platform team must ship a region-aware routing config (they say "probably week 4"), and a privacy review is required before any customer data moves. Your PM wants a private preview for three named customers by week 8.

## Your task
- [ ] Write a decomposition into 5-7 vertical slices, with an owner, rough duration and dependency for each, and mark the critical path.
- [ ] Write a risk register with at least four risks (likelihood, impact, owner, mitigation, trigger date).
- [ ] Explain in 3-4 sentences how you assigned the SDE II and the 50% engineer, and why.
- [ ] Draft the week-5 status update assuming the routing config has slipped to week 7 (colour, facts, options, recommendation, ask).

## Hints
<details><summary>Hint 1</summary>What could you build and test before the routing config lands? Think stubs, a feature flag, a single-region test path, and a contract agreed with the platform team in week 1.</details>
<details><summary>Hint 2</summary>The privacy review has a queue. When does it need to start for preview at week 8 to be possible?</details>

## What good looks like
- Slices are vertical and independently testable, not "storage / API / UI" layers.
- The riskiest unknowns (routing dependency, privacy review) are addressed in the first two weeks.
- Each risk has a concrete trigger date and a fallback, not just "monitor".
- Neither the SDE II nor the 50% engineer is placed alone on the critical path; growth work has a reviewer.
- The status update is honest (likely yellow or red), quantifies the impact and offers options with a recommendation.
- Integration, rollout and on-call readiness have an explicit owner.

## When you're done
Run `/learn:practice Technical Leadership of a Project` in Claude Code and paste or point to your answer for feedback.
