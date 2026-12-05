# Delivering Results with Ownership — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L4 → L5: SDE II, Owning Features → Delivering Results with Ownership
> **Level:** beginner

---

## Positioning
At L4 you deliver well-scoped tasks that someone else broke down, and you are mostly measured on whether they work. At L5 you own a feature from ambiguous ask to launch: you scope it, estimate it, notice when the plan is going wrong, and say so early enough for someone to act. Three Amazon Leadership Principles are publicly named for this: Ownership, Deliver Results and Dive Deep. The shift is from "I finished my tickets" to "the feature landed, and nobody was surprised along the way".

## Core Mechanism

### 1. Scoping and estimates
- **Scope before you estimate.** Write the feature as a list of customer-visible capabilities, then cut it into milestones that each deliver something testable. Mark the minimum launchable slice and what can follow.
- **Break work down until tasks are small.** Tasks of one to three days are estimable; "build the backend" is not. The breakdown itself often reveals missing work: migrations, alarms, load tests, security review, documentation, rollout.
- **Estimate in ranges with assumptions.** "3-5 weeks, assuming the payments API supports idempotency keys and security review takes under a week" is more honest and more useful than "4 weeks". Assumptions are where the risk lives.
- **Account for the work nobody lists.** Code review turnaround, on-call weeks, operational load, holidays, and integration with other teams usually account for a large share of elapsed time. Use your team's historical throughput, not ideal-day maths.
- **Identify the long poles early.** Anything that depends on another team, a security or legal review, a hardware or capacity request, or a new technology should start first.

### 2. Dive deep
- **Know your system at the level of detail where problems hide.** Dive Deep, as Amazon publicly describes it, means leaders operate at all levels, stay connected to the details, audit frequently and are sceptical when metrics and anecdotes differ.
- **Verify, do not assume.** When a dashboard says latency is fine but a customer reports slowness, look at the raw data: a specific request ID, a percentile you are not graphing, one marketplace, one client version.
- **Follow the anomaly to the bottom.** A flaky test, a small error-rate bump after each deploy, or an estimate that slipped twice are signals. Ask "why" until you reach a cause you can act on.
- **Bring data to discussions.** "The p99 doubled after the dependency upgrade on the 12th; here is the graph" moves decisions faster than "it seems slower".

### 3. Raising blockers early
- **Bad news does not improve with age.** The cost of a slip grows the later it is known, because fewer options remain (cut scope, add help, move the date, change approach).
- **Raise a blocker with options, not just a problem.** Say what is blocked, the impact on the date, what you have tried, and two or three options with a recommendation.
- **Separate "at risk" from "blocked".** A simple status vocabulary (on track / at risk / blocked) with a reason and a "path to green" makes status updates honest and scannable.
- **Ownership includes things outside your code.** If a dependency team's API will not be ready, you chase it, escalate through your manager if needed, and plan a workaround; you do not wait and report the slip on launch day.
- **Disagree and commit, then deliver.** Raise concerns clearly while the decision is open; once it is made, commit fully and make it succeed.

## Analogy
Owning a feature is like being the general contractor on a kitchen renovation. You break the job into trades and order of work, you know the custom countertop has a six-week lead time so you order it on day one, you check the plumbing yourself rather than trusting a photo, and when the tile is back-ordered you call the homeowner that day with choices, not the day before the party.

What it does NOT cover: renovation tasks are well understood; software estimates carry more unknowns, so ranges, assumptions and early prototypes matter more than in construction.

## Worked Example
You own "save for later in cart" and send a weekly status update. Week 3:

```text
Feature: Save for later        Target: launch week of the 24th        Status: AT RISK

Done this week
  - Storage schema and APIs (Get/Move/Delete) merged; load tested to 2x expected peak.
Risk
  - Cart service team's change to expose item move events slipped from week 3 to week 5.
    Impact: our launch slips ~2 weeks if we wait.
Options
  A. Wait for the event: launch ~2 weeks late, cleanest design.
  B. Poll cart state every 60 s for v1, switch to events later: launch on time,
     +~3% read load on cart service (confirmed acceptable with their on-call lead), 2 days extra work.
  C. Launch without cross-device sync: on time, worse experience on mobile.
Recommendation: B. Need decision by Wednesday to hold the date.
Dive deep note
  - p99 for MoveItem is 180 ms vs 60 ms target; traced to an extra serialisation step
    on items with >50 attributes. Fix in review.
```

## Common Misconceptions
- "A single-number estimate shows confidence." It hides assumptions; ranges with stated assumptions are more trustworthy.
- "Raising a risk early looks like I can't deliver." Surfacing it late is what damages trust.
- "Dive deep means doing everything yourself." It means knowing the details well enough to spot problems and ask the right questions.
- "Ownership stops at my team's code." Owners chase dependencies and fix what blocks the customer outcome.
- "Delivering results means hitting the original date at any cost." It means delivering the customer outcome with a high bar; sometimes the right call is to cut scope or move the date openly.

## Socratic Check
1. You estimated six weeks. In week two you learn a dependency needs a security review that typically takes three weeks and has not started. What do you do today?
<details><summary>Answer</summary>Request the review immediately, update the status to "at risk" with the new critical path, and present options: parallelise other work, reduce the scope that needs review, or move the date. Tell your manager and stakeholders now, with a recommendation, rather than waiting to see whether it resolves.</details>

2. Your dashboard shows p99 latency is within target, but two customers complain the feature is slow. How do you dive deep?
<details><summary>Answer</summary>Treat the anecdote as data that contradicts the metric. Look up their specific requests by ID, check other percentiles (p99.9), segment by region, device or client version, and check client-side timing, not only server time. Either the metric is measuring the wrong thing or the customers are in a segment the aggregate hides.</details>

---

## Quick Summary
- Scope into testable milestones; break work into small tasks; estimate in ranges with assumptions.
- Start long poles and cross-team dependencies first; use historical throughput.
- Dive deep: verify with raw data, chase anomalies, be sceptical when metrics and anecdotes disagree.
- Raise risks early with impact, options and a recommendation; use on track / at risk / blocked.
- Ownership extends to dependencies and to delivering the customer outcome.

## Next Steps
- Practise: `/learn:practice Delivering Results with Ownership`
- Quiz: `/learn:quiz Delivering Results with Ownership`
