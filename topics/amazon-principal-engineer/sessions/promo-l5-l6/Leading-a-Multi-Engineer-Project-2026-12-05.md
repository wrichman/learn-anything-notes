# Leading a Multi-Engineer Project — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L5 → L6: SDE III, Senior Engineer → Leading a Multi-Engineer Project
> **Level:** intermediate

---

## Positioning
At L5 you own a feature and deliver it mostly through your own work. At L6 you are expected to lead a project that needs several engineers, often three to eight across one or two teams, for one or more quarters. You are the technical lead: you set the architecture, split it into components others can own, track milestones and risks, and unblock people, while still writing some code. Your output is measured by what the group delivers, not by your commit count.

## Core Mechanism

### 1. Two-pizza teams and ownership boundaries
- **Small, autonomous teams.** Amazon publicly describes "two-pizza teams": teams small enough to be fed by two pizzas, each owning its services end to end with clear APIs between them. Small teams communicate less and move faster; the cost is that work spanning teams needs explicit coordination.
- **Design along team boundaries.** Conway's law says system structure mirrors communication structure. When your project spans two teams, put the component boundary where the team boundary is, with a written API contract, rather than having both teams edit the same code.
- **Single-threaded ownership.** Each component, and the project overall, should have one clearly named owner whose main focus it is. Shared ownership ("the team owns it") usually means nobody drives it.
- **Make the dependency explicit.** For cross-team work, agree in writing what each team delivers, by when, and how you will integrate and test. Treat the other team's roadmap as a constraint you negotiate, not an assumption.

### 2. Milestones and risk
- **Milestones are demonstrable outcomes, not activity.** "Order events flow end to end in the test environment for one marketplace" is a milestone; "backend 50% done" is not. Each milestone should be something you can demo or test.
- **Build the thinnest end-to-end slice first.** Connect all components early with minimal functionality. Integration problems show up in week three instead of week twelve.
- **Front-load the risk.** Rank unknowns by probability and impact. Spike or prototype the riskiest ones first (new technology, performance assumptions, other teams' readiness). A plan that does the easy parts first looks on track until it suddenly is not.
- **Keep a risk register.** For each risk: description, likelihood, impact, owner, mitigation and trigger ("if the load test on the 14th shows p99 > 200 ms, we switch to option B"). Review it weekly.
- **Report status honestly and briefly.** Green / yellow / red per milestone with the reason and path to green. Escalate a yellow before it turns red.
- **Decide fast on two-way doors.** Most project decisions are reversible; as tech lead, make them quickly and save deliberation for one-way doors.

### 3. Delegating components
- **Delegate outcomes, not tasks.** Give each engineer a component with a clear interface, requirements, and the "why"; let them own the design within those constraints and present it for review. Ownership grows engineers and scales you.
- **Match scope to the person.** Stretch assignments for someone ready to grow, with more frequent check-ins; well-defined components for someone new to the codebase; the riskiest integration often stays with you or your most experienced engineer.
- **Set up the interfaces first.** Agree API contracts, data schemas and test fixtures before parallel work starts, so people can build against mocks without waiting.
- **Inspect without micromanaging.** Regular design reviews, code reviews on key changes, short weekly one-to-ones on progress and blockers. Ask "what would make this go faster?" more than "is it done?"
- **Keep the critical path in view.** Know which component everything else waits on, and put your own time there when it slips: pair, review faster, cut scope, or take a piece yourself.

## Analogy
A tech lead is like the head chef of a busy kitchen. Each station (grill, sauce, pastry) has one owner who decides how to run it; the head chef defines the menu, the timing of each course and the handoffs between stations, tastes early, and steps in at whichever station is falling behind. The head chef still cooks, but mostly where it unblocks the whole service.

What it does NOT cover: a kitchen repeats the same menu nightly. A software project is usually a one-off with real unknowns, so risk management and the early end-to-end slice matter far more than in a well-rehearsed service.

## Worked Example
Project: migrate order-history storage to a new data store with zero downtime. Five engineers, two teams, two quarters.

```text
Components and owners
  C1 Dual-write library (Engineer A, stretch, weekly review with lead)
  C2 Backfill pipeline (Engineer B)
  C3 Read-path switch + consistency checker (Engineer C)
  C4 API changes in the consuming team's service (Engineer D, other team; contract signed week 1)
  C5 Load testing + rollout plan (lead + Engineer E)

Milestones (demonstrable)
  M1 wk 3   One test order written to both stores and read back via the new path (thin slice)
  M2 wk 7   Backfill of 1% of history; checker reports < 0.01% mismatch
  M3 wk 11  Shadow reads in production, one Region, mismatch < 0.001% for 7 days
  M4 wk 16  Reads switched in all Regions, old store read-only
  M5 wk 22  Old store decommissioned

Risk register (top 3)
  R1 New store write latency under peak unknown   High/High  -> load test in wk 2 (spike), trigger: p99 > 50 ms -> batch writes
  R2 Consuming team's capacity in Q2              Med/High   -> contract + their PM's sign-off, fallback: lead builds C4
  R3 Backfill throttled by source DB              Med/Med    -> rate-limited backfill, run off-peak
```

## Common Misconceptions
- "The tech lead should write the hardest code." The lead's highest-leverage work is often architecture, unblocking and the riskiest integration, not the most code.
- "Shared ownership is more collaborative." Without a single-threaded owner, decisions stall.
- "Do the easy parts first to build momentum." Doing risky parts first is what keeps the schedule real.
- "Delegating means handing off and checking at the end." Delegation needs clear interfaces, regular inspection and support.
- "Percentage complete is a good status." Demonstrable milestones are the honest measure.

## Socratic Check
1. In week 5, Engineer C's read-path switch is two weeks behind, and M3 depends on it. Everything else is on track. What do you do?
<details><summary>Answer</summary>Recognise it is on the critical path. Find out why (unclear requirements, a hard technical problem, overload, a blocker). Options: pair with C, take over a sub-piece yourself, cut scope for M3 (e.g. shadow reads for one API first), or move someone from a non-critical component. Update the status to yellow with a path to green, and do it without taking ownership away from C unless they ask.</details>

2. Why sign an API contract with the consuming team in week 1 rather than when you need their change in week 10?
<details><summary>Answer</summary>Their work is a cross-team dependency and a long pole: they need to plan it into their roadmap, and both teams can build in parallel against the agreed contract. Waiting until week 10 makes their capacity a surprise risk on the critical path. An early contract also surfaces disagreements about the interface while they are cheap to resolve.</details>

---

## Quick Summary
- Small autonomous teams own services end to end; align component boundaries with team boundaries.
- Give every component, and the project, a single-threaded owner.
- Milestones are demonstrable; build a thin end-to-end slice first; tackle the riskiest unknowns early.
- Keep a risk register with owners, mitigations and triggers; report status honestly.
- Delegate outcomes with clear interfaces, inspect regularly, and spend your time on the critical path.

## Next Steps
- Practise: `/learn:practice Leading a Multi-Engineer Project`
- Quiz: `/learn:quiz Leading a Multi-Engineer Project`
