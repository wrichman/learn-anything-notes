# Design Docs for Features — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~60 min

## Scenario

Your team runs a multi-tenant Azure-hosted API for managing device configurations. Customers report that bulk updates (applying a config to 10k+ devices) time out: today `POST /configs/{id}/apply` processes every device synchronously within one HTTP request, and fails for anything above roughly 2,000 devices. Support tickets on this have tripled this quarter, and two large enterprise customers have escalated.

You've been asked to design "bulk apply" and get it reviewed within two weeks. Facts you've gathered:
- Peak: ~50 bulk applies per minute across all tenants; the largest tenant has 250k devices.
- The device-update path is idempotent per device.
- A shared job-orchestration service run by another team exists, with its own quotas and onboarding process.
- The public API is versioned; existing clients call the synchronous endpoint and must keep working.

## Your task

- [ ] Write sections 1–5 of the design doc: problem (with a measurable goal), goals and non-goals, constraints, at least two real options with pros/cons, and the decision with the trade-off you accept.
- [ ] Write the "Rollout, back-compat and rollback" section in 5–8 bullets.
- [ ] List your reviewers by role and the specific ask for each.
- [ ] Write an "Open questions" list (at least three) with owners.
- [ ] A reviewer comments: "Why not just raise the HTTP timeout to 10 minutes?" Write your reply (max 100 words).

## Hints
<details><summary>Hint 1</summary>Realistic options include: (A) raise timeouts / batch inside the request; (B) a new async endpoint that returns 202 Accepted with an operation ID the client polls (the long-running-operation pattern common in Azure APIs), processed by your own queue + workers; (C) the same async API surface, but backed by the shared orchestration service. Compare on effort, dependency risk, operability and quota.</details>
<details><summary>Hint 2</summary>Non-goals are your friend: e.g. "no cancellation in v1", "no cross-tenant bulk operations", "the synchronous endpoint is not changed". For reviewers, think about who owns every surface you touch: API review/governance, the orchestration team, your lead, and anyone who looks at quota/capacity.</details>

## What good looks like
- The problem statement uses numbers (failure threshold, ticket trend, target scale) and a measurable success goal.
- At least two genuinely viable options, each with honest cons; the decision names the trade-off accepted.
- Back-compat is explicit: the existing synchronous endpoint keeps working; the new API follows the team's API guidelines (e.g. async operation pattern) and is behind a flag.
- Failure handling covered: partial failures, retries relying on per-device idempotency, per-device result reporting.
- Reviewers are named by role with focused asks; open questions have owners.
- The timeout reply explains why (connection limits, client/gateway timeouts, no progress visibility, retry storms) without being dismissive.

## When you're done
Run `/learn:practice Design Docs for Features` in Claude Code and paste or point to your answer for feedback.
