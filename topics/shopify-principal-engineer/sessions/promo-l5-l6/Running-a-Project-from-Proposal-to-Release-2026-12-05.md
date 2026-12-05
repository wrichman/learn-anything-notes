# Running a Project from Proposal to Release — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L5 → L6: Senior Developer, Owning Projects → Running a Project from Proposal to Release
> **Level:** intermediate

---

## Positioning
At L5 you ship well-defined pieces of a project. At L6 you *own* the project: you shape the proposal, prove the risky part with a prototype, break the build into milestones other developers can pick up, decide when it is ready to release, and keep everyone informed without being asked. Shopify has publicly described a lightweight, phased project framework (often referred to as GSD) in which projects move through stages such as proposal, prototype, build and release, with short written weekly updates and review points between stages. The exact process varies by team; the skills transfer anywhere.

## Core Mechanism

### 1. Proposal and prototype
- **Start with the problem, not the solution.** A proposal answers: who has the problem (which merchants, buyers, partners or internal teams), how we know, why now, what success looks like, and what is explicitly out of scope.
- **Keep it short and decision-oriented.** One to three pages: problem, proposed approach, alternatives considered, risks and unknowns, rough size, and what you need from others. Reviewers should be able to say "go", "no" or "not yet".
- **Name the riskiest assumption.** Every project has one or two things that, if wrong, sink it: a query that may not scale, an API a partner may not adopt, a UX that merchants may not understand. The prototype phase exists to test those cheaply.
- **Prototype to learn, not to ship.** Time-box it (often one to three weeks). Outcomes are evidence: a benchmark, a spike branch, a clickable mock tested with a few merchants. It is a success if it kills or reshapes a bad idea early.
- **Get the right reviewers.** Owners of the components you will touch, the people responsible for reliability of hot paths, and product/UX partners. Ask for their input at proposal time, not at code review time.

### 2. Build and release
- **Milestones that each deliver something real.** Slice the build into two-to-four-week milestones that each end in something deployable and observable (behind a flag), not "backend done" and "frontend done".
- **Make work parallelisable.** Agree interfaces and data shapes early so others can build against them. Keep a visible list of tasks with owners. As the lead, you unblock others before you write your own code.
- **Manage scope actively.** Keep a "not doing" list. When new requests appear, trade them against existing scope or the date; do not silently absorb them.
- **Define "ready to release" up front.** Rollout plan by shop, monitoring and alerts, runbook for the new failure modes, support and documentation updated, API changes versioned, data migrations complete, and a rollback plan. Avoid starting risky rollouts close to known peak periods such as Black Friday/Cyber Monday.
- **Release is a phase, not a moment.** Staged rollout, watch metrics against the success criteria, fix issues, then remove flags and dead code. The project ends with a short retrospective and the measured result, not at the 100% rollout.

### 3. Weekly updates
- **Short, written, every week.** A few sentences that someone outside the team can read in a minute: status (on track / at risk / off track), what changed since last week, what is next, risks and asks.
- **Lead with the change.** "We moved the release from week 6 to week 8 because the backfill is 3x slower than estimated" beats a list of tasks completed.
- **Be honest early.** An "at risk" update with a plan is valuable; a surprise "off track" in the final week damages trust. Status colour should reflect your real confidence.
- **Make asks explicit.** "Need a decision from the checkout team on X by Thursday" gets action; "some dependencies" does not.
- **Updates are also your record.** Written updates become the project's history and a big part of how your impact is understood.

### Phase-review checklist
Proposal: problem, evidence, success metric, out of scope, riskiest assumption. Prototype: what you learned, go/no-go. Build: milestones, owners, interfaces. Release: rollout plan, monitoring, rollback, support ready. After: measured result and retrospective.

## Analogy
Running a project is like leading a multi-day hike. The proposal is choosing the route and saying why; the prototype is scouting the river crossing before committing the group; the build is daily stages with someone responsible for each pack; the weekly update is the radio check-in with base camp: where we are, whether we are on schedule, and what we need.

What it does NOT cover: hiking routes rarely change while you walk them. Software projects often learn something mid-build that should change the destination; a good lead says so rather than finishing the original route.

## Worked Example
Project: "Let merchants schedule price changes for a future time" (for example, a sale that starts at midnight).

```text
Proposal (2 pages)
  Problem: merchants staying up to change hundreds of prices manually; tickets show errors and late starts.
  Success: share of sale starts done via scheduling; errors in price changes; zero late starts > 5 min.
  Out of scope: recurring schedules; scheduling for anything other than price.
  Riskiest assumption: applying 100k price changes for one shop at exactly 00:00 without hurting checkout.

Prototype (2 weeks)
  Benchmark: batched updates of 100k variants took 9 minutes and spiked DB load.
  Decision: change approach -> apply over a window starting 10 min early with "effective_at" on the price,
  so storefront reads choose the right price at the exact time. Proposal updated, reviewers re-approved.

Build milestones
  M1 data model + effective_at reads behind flag (shop-level)   M2 scheduling API (GraphQL Admin, new version)
  M3 admin UI                                                   M4 monitoring, runbook, support docs

Weekly update, week 5
  Status: At risk (was On track).
  Changed: M2 slipped 1 week; API review asked for a different input shape for bulk schedules.
  Next: finish M2, start M3 in parallel using mocked API.
  Risks: release would land 2 weeks before a peak sale period.
  Ask: product decision by Friday on releasing to staff shops only until after the peak.
```

## Common Misconceptions
- "The proposal is bureaucracy before the real work." A short proposal is the cheapest place to catch a wrong problem or a wrong approach.
- "A prototype should become the first version." Prototypes are built to learn; keep the knowledge, not necessarily the code.
- "If I report 'at risk', I look bad." Leads lose trust for surprises, not for early, specific risk reports with a plan.
- "Release means 100% rollout." Release includes measuring the outcome, cleaning up flags and capturing lessons.
- "Owning a project means writing most of the code." At L6, unblocking others, keeping scope honest and communicating often matter more.

## Socratic Check
1. Two weeks into the build, a stakeholder asks to add recurring schedules "since you're in there anyway". How do you respond?
<details><summary>Answer</summary>Make the trade-off visible: estimate it, show what it would push out (date or another milestone), and ask the decision-maker to choose. Default to adding it to a follow-up or the "not doing" list unless it is necessary for the stated success metric. Record the decision in the next weekly update.</details>

2. Your prototype shows the original approach cannot meet a performance requirement. What do you do with the proposal?
<details><summary>Answer</summary>Update the proposal with the evidence and a revised approach (or a recommendation to stop), and go back to reviewers for a fresh go/no-go. That is the prototype phase working as intended; continuing silently with a known-bad approach wastes the build phase.</details>

---

## Quick Summary
- Proposals are short and decision-oriented: problem, evidence, success, out of scope, riskiest assumption.
- Prototypes are time-boxed experiments that test the riskiest assumption; reshaping or stopping is a valid result.
- Build in milestones that each end in something deployable; manage scope with an explicit "not doing" list.
- Define "ready to release" early, roll out in stages, and finish with a measured result and retrospective.
- Weekly written updates lead with change, status and explicit asks; report risk early.

## Next Steps
- Practise: `/learn:practice Running a Project from Proposal to Release`
- Quiz: `/learn:quiz Running a Project from Proposal to Release`
