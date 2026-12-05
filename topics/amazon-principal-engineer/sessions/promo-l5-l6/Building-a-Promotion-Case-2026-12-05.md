# Building a Promotion Case — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L5 → L6: SDE III, Senior Engineer → Building a Promotion Case
> **Level:** intermediate

---

## Positioning
At L5 promotion feels like something that happens to you when your manager decides you are ready. At L6 and beyond it is a case that must be made in writing to people who have never worked with you, and that case is only as strong as its evidence. The shift is from "I work hard and ship a lot" to "here is sustained, documented evidence that I already operate at the next level, mapped to the published expectations, with people outside my team who will vouch for it." You do not write the case alone, but you own the evidence it is built from.

## Core Mechanism

### 1. Evidence against the next level, not the current one
- **Start from the role guideline for the target level.** Engineering ladders (Amazon's included) describe levels in terms of scope, ambiguity, impact and influence. For L5 → L6, the common deltas are: problems that span multiple teams or systems, ambiguous problems you defined yourself, designs others build on, and raising the engineering bar of people around you.
- **Doing more L5 work is not L6 evidence.** Shipping ten well-scoped features shows excellent L5 performance. One ambiguous cross-team problem you framed, designed and drove to an outcome is closer to L6.
- **Sustained, not one-off.** Promotion processes generally look for a pattern over a meaningful period (commonly two or more examples across several months), so one heroic launch is weak on its own.
- **Impact is measured, not described.** "Improved reliability" becomes "reduced Sev-2 pages for the order pipeline from 9 per month to 2 over two quarters by redesigning retry handling across 3 services".

### 2. Leadership Principles in practice
- **Amazon's Leadership Principles are the shared vocabulary** used in hiring, feedback and promotion. A case that maps evidence to them reads naturally to reviewers.
- **Show the principle through actions, not labels.** "Showed Ownership" is a label. "Noticed the alarms for a neighbouring team's dependency were missing, wrote the alarms, and handed them over with a runbook" is evidence of Ownership.
- **Include tension.** Strong cases show judgment where principles pull against each other: Bias for Action vs Insist on the Highest Standards, Frugality vs Think Big. Explaining how you resolved the tradeoff is senior-level evidence.
- **Don't chase every principle.** A focused case with deep evidence on the principles most relevant to the level beats a checklist with one weak line per principle.

### 3. The document and the people
- **The written case.** Commonly described: the manager writes a promotion document (narrative, not slides) summarizing scope, impact and examples, supported by written feedback from peers and stakeholders. Your job is to make the manager's job easy: keep a running "brag document" of examples with dates, metrics, links to design docs and launches.
- **Feedback providers.** Reviewers weigh feedback from senior engineers and partner teams heavily, especially people at or above the target level who have seen your work directly. Choose people who can speak to specific examples, and tell them which examples.
- **Sponsors versus mentors.** A mentor advises you. A sponsor is a senior person who uses their credibility on your behalf: puts you on visible problems, speaks for you in calibration. Sponsorship is earned by doing high-quality work on problems the sponsor cares about and making that work visible to them.
- **Gaps are found early, not at review.** Ask your manager to "pre-read" your case against the next level six months ahead and name the gaps. Then pick work that closes them.

### Promotion-case checklist
Target-level guideline in hand; 3-5 examples at next-level scope with metrics and dates; mapping to the most relevant LPs; 4-6 feedback providers who saw the work, including at least one senior engineer outside your team; known gaps addressed or explained; manager has pre-read it.

## Analogy
A promotion case is a design review for your career. The reviewers did not build the system; they need the problem statement, the evidence, the tradeoffs and endorsements from people who ran it in production.

What it does NOT cover: a design review evaluates one artifact; a promotion case evaluates a sustained pattern, and the timing also depends on business need and calibration across many candidates, which you do not control.

## Worked Example
One example, rewritten from activity to next-level evidence:

```text
BEFORE (activity)
  - Worked on the inventory sync project
  - Fixed lots of bugs, on-call hero during peak
  - Helped onboard two new hires

AFTER (L6 evidence)
  Example 2: Inventory sync redesign (Feb-Aug)
  Scope: 3 teams (inventory, fulfilment, catalog); no owner when I picked it up.
  Problem I framed: nightly batch sync caused stale stock for up to 24h;
    oversell cancellations at 0.8% of orders during peak.
  What I did: wrote the design doc (event-driven sync with idempotent
    consumers), ran the review with 2 senior engineers from partner teams,
    split the work across 4 engineers, built the reconciliation job myself.
  Result: staleness p99 from 24h to 90s; oversell cancellations 0.8% -> 0.1%
    through the next peak.
  LPs: Ownership (picked up unowned cross-team problem), Dive Deep
    (root-caused staleness to batch window), Deliver Results.
  Feedback: senior engineer on fulfilment team (design reviewer);
    catalog team engineer (consumer of the new events).
```

## Common Misconceptions
- "If I work hard, my manager will notice." Managers advocate with evidence; make the evidence easy to find and specific.
- "More output equals promotion." Volume at current scope demonstrates the current level.
- "Promotion is a reward for past performance." It is a judgment that you are already operating at the next level and will keep doing so.
- "Feedback should come from my closest friends." It should come from people who saw the relevant work, ideally senior and cross-team.
- "Sponsors are just networking." Sponsorship follows trust built from high-quality work the sponsor has seen.

## Socratic Check
1. Your manager says, "You're a top L5, but I don't have L6 evidence." Your last year: 14 features shipped on time, excellent code reviews, top on-call. What is missing and how do you get it in six months?
<details><summary>Answer</summary>Scope and ambiguity: there is no example of a cross-team or ambiguous problem you framed and drove, or of your design being the foundation others built on. Ask the manager to point you at an unowned or cross-team problem, write the design and lead others through it, measure the outcome, and line up a senior reviewer from a partner team who can give feedback.</details>

2. Why is "Showed Bias for Action" weaker evidence than a story where you chose to delay a launch?
<details><summary>Answer</summary>The label asserts a principle without showing judgment. A story where Bias for Action pulled against Insist on the Highest Standards, and you explained the data that led you to delay (or ship with a guardrail), demonstrates the tradeoff reasoning reviewers associate with seniority.</details>

---

## Quick Summary
- Gather evidence against the next level's guideline: scope, ambiguity, cross-team impact, influence.
- More work at the current scope is not next-level evidence; sustained patterns beat one-off heroics.
- Map examples to Leadership Principles through specific actions and tradeoffs, with metrics and dates.
- Feedback from senior and cross-team people who saw the work carries weight; sponsors are earned through visible, high-quality work.
- Ask for a gap analysis early and pick work that closes the gaps.

## Next Steps
- Practise: `/learn:practice Building a Promotion Case`
- Quiz: `/learn:quiz Building a Promotion Case`
