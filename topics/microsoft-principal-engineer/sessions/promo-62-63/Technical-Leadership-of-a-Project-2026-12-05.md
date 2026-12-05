# Technical Leadership of a Project — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 62 → 63: Senior SDE, Leading Projects → Technical Leadership of a Project
> **Level:** intermediate

---

## Positioning
Senior SDE (63) is typically the first level where you are accountable for the outcome of a multi-engineer project rather than your own work items. Promotion cases at this level usually hinge on evidence that a project of 3-6 engineers landed predictably because of how you split the work and managed risk, not because you wrote the most code.

## Core Mechanism

### What "tech lead" means without being a manager
You own: the technical plan, the decomposition, the critical path, risk visibility and the quality bar. Your engineering manager owns people, staffing and performance. Your PM owns the "what and why". Make this split explicit at kickoff so nobody assumes someone else is tracking the risk.

### Splitting work across engineers
1. **Decompose into vertical, independently shippable slices.** Prefer "end-to-end path for one job type behind a feature flag" over "Alice does the storage layer, Bob does the API". Horizontal splits create integration risk that surfaces only at the end.
2. **Define interfaces first.** Agree contracts (API shape, schema, event format) in week 1 and land them as stubs or mocks so engineers can work in parallel against them.
3. **Find the critical path and the riskiest unknown.** Put a spike on the unknown first ("can the downstream quota support us?"). Do not leave the hardest integration for the last sprint.
4. **Match work to people deliberately.** Give the critical path to someone with the context to move fast; give stretch work to people who need growth, with you as reviewer. Don't take the critical path yourself if it means you stop reviewing and unblocking; a lead who disappears into code becomes the bottleneck.
5. **Size in days, with a confidence level.** Work items above about 3-5 days hide uncertainty; split them. Track "done" as merged, deployed to a ring and validated, not "code complete".
6. **Own the seams.** Integration tests, end-to-end environments, feature flags and the rollout plan belong to the lead, because they belong to nobody else.

### Tracking risk
- **Keep a risk register** (a short table in the project doc or ADO): risk, likelihood, impact, owner, mitigation, trigger date ("if the dependency's API isn't in their prod by Mar 1, we fall back to polling").
- **Dependencies are the top risk at Microsoft scale.** Another team's deliverable, a platform upgrade, a security/privacy review (SDL, threat model), a compliance or accessibility sign-off. Get dates in writing, confirm in their planning tool, and add a check-in a few weeks before you need it.
- **Use leading indicators.** Burndown against the plan, number of open blockers older than 2 days, PRs waiting for review, flaky test count, scope additions since kickoff. Lagging indicators (missed date) arrive too late.
- **Status colour must mean something.** Green: on track with known risks mitigated. Yellow: at risk, recovery plan exists, needs no help yet. Red: will miss without a decision or help. Turning red early with options is a strength; "watermelon" status (green outside, red inside) erodes trust fastest.
- **Escalate with options, not just problems.** "We're 2 weeks behind on X. Options: cut Y (impact...), add an engineer from Z (ramp cost...), slip GA to April. I recommend cutting Y."

### Operating rhythm
- Kickoff doc: goal, non-goals, design link, milestones, owners, risks, exit criteria.
- Short weekly tech sync focused on blockers and risks, not round-robin status.
- Weekly written status to EM/PM/stakeholders (3-5 lines).
- Milestone reviews: demo working software, re-plan the rest.
- Retro at the end; feed lessons into the next plan.

## Analogy
A tech lead is a general contractor on a house build. They don't lay every brick, but they sequence trades so the plumber isn't waiting on the framer, chase the permit office early, and tell the owner the week the tiles are delayed, not the day before move-in.

What it does NOT cover: software requirements change mid-build far more than houses do, and your "trades" are peers whose growth you are partly responsible for.

## Worked Example
Project: add customer-managed key (CMK) encryption to a storage-backed Azure service. Four engineers, one quarter, dependency on the Key Vault integration library team and a security review.

Plan excerpt from the project doc:

```text
Slices (vertical, each behind flag CmkEnabled)
  S1  Spike: wrap/unwrap latency + throttling with Key Vault in test region  (Lead, wk1)
  S2  Contract: CMK config API shape + schema version 3 stub merged        (Priya, wk1-2)
  S3  Write path encrypts new data with DEK wrapped by customer key       (Priya, wk2-5)
  S4  Read path + key-rotation handling                                   (Sam, wk3-6)  stretch, Lead reviews
  S5  Key revoked/unavailable -> fail closed + customer-facing error + alert (Jo, wk4-7)
  S6  E2E tests, ring rollout plan, TSG for on-call                        (Lead + Jo, wk6-9)

Critical path: S1 -> S3 -> S6

Risk register
| Risk                                   | L | I | Owner | Mitigation / trigger                              |
| KV library v2 not GA before wk5        | M | H | Lead  | Confirmed date in their backlog; fallback to v1 API if not in prod by wk4 |
| Security review queue ~3-4 weeks       | H | M | Lead  | Threat model submitted wk2, not wk8                |
| Unwrap latency breaks read p99         | M | H | Sam   | S1 spike; cache unwrapped DEK with TTL             |
| Sam new to the codebase                | M | M | Lead  | Pair on first PR; S4 not on critical path          |
```

Week-6 status: "Yellow. S3 done and in Ring 0. KV v2 slipped to wk7; we switched S4 to the v1 API per trigger in the risk register (cost: ~3 days rework later). Security review approved. No help needed; GA date unchanged."

## Common Misconceptions
- "The tech lead should take the hardest task." Often the lead should de-risk it (spike, interface) and then hand it off, staying free to review and unblock.
- "Split by layer so everyone owns a component." Horizontal splits defer integration risk to the end.
- "Reporting yellow or red looks bad." Surprise reds look bad; early, specific reds with options build credibility.
- "Risk tracking is the PM's or EM's job." Technical and dependency risk is yours; they need you to surface it.
- "Code complete means done." Done means deployed, validated in a ring, with telemetry and a TSG.

## Socratic Check
1. Halfway through, an engineer's slice keeps slipping by "two more days" every standup. What do you do?
<details><summary>Answer</summary>Treat repeated small slips as a leading indicator. Sit down with the engineer, split the remaining work into concrete pieces, find the actual blocker (unclear requirement, unfamiliar code, environment, dependency) and pair or reassign part of it. Update the plan and status honestly; if it hits the critical path, raise options with the EM/PM now rather than at the milestone.</details>

2. Why write a trigger date next to each mitigation in the risk register?
<details><summary>Answer</summary>A trigger turns a vague worry into a decision made in advance: on that date, if the condition isn't met, you execute the fallback without another meeting. It prevents slow drift where everyone hopes the dependency will land, and it gives stakeholders a known decision point.</details>

---

## Quick Summary
- Clarify lead vs EM vs PM ownership at kickoff.
- Split into vertical, flag-gated slices with interfaces agreed first; de-risk the biggest unknown early.
- Keep a risk register with owners, mitigations and trigger dates; dependencies are the main risk.
- Status colours must be honest; escalate early with options and a recommendation.
- Own the seams: integration, rollout, TSGs.

## Next Steps
- Practise: `/learn:practice Technical Leadership of a Project`
- Quiz: `/learn:quiz Technical Leadership of a Project`
