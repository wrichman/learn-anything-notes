# Operating Plans & Executive Communication — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L6 → L7: Principal SDE, Org-Wide Direction → Operating Plans & Executive Communication
> **Level:** advanced

---

## Positioning
At L6 you contribute estimates and technical input to your team's plan, and you present to your manager and peer teams. At L7 you help shape the organization's annual plan itself: which bets get funded, what the headcount buys, which risks leadership must accept, and how that is explained to directors and VPs who will read the document carefully and ask hard questions. Amazon publicly describes an annual operating planning cycle (commonly called OP1, with a later refinement called OP2) built on written narratives. The principal's value in that process is technical truth: realistic estimates, honest risk, and tradeoffs framed so leaders can make real choices.

## Core Mechanism

### 1. Annual planning narratives
- **Structure.** A typical planning narrative covers: what happened last year against goals (with data, including misses), customer and business context, the proposed goals for next year with measurable targets, the initiatives that achieve them, resources requested, risks and dependencies, and what will not be done.
- **Goals are measurable and owned.** "Improve checkout reliability" becomes "checkout availability 99.95% → 99.99% by Q3, owned by the payments team". Inputs (things the team controls) are distinguished from outputs (results that depend on customers and markets).
- **Engineering work competes on the same page as features.** Reliability, security, tech debt and platform work need the same clarity of customer impact and return as new features, or they will be cut. Express them as risk reduced, cost avoided or velocity gained.
- **Show the baseline.** "Keep the lights on" work (operations, compliance, maintenance) is often a large share of capacity. Making it visible prevents plans that assume 100% of headcount is available for new work.

### 2. Headcount tradeoffs
- **Present options, not a single ask.** Typical form: at current headcount we deliver A and B; with +N we add C; at −N we drop B and accept risk R. Leaders decide better when they see the curve.
- **Tie headcount to outcomes.** "+4 engineers" means nothing; "+4 engineers delivers multi-region failover in Q2 instead of Q4, reducing the exposure window for a regional event by two quarters" is decidable.
- **Account for ramp-up and hiring time.** New hires take time to recruit and become productive; a plan that assumes full productivity in month one is wrong. Two-pizza team sizing and team topology also constrain how fast work can absorb people.
- **Name the cheaper alternatives.** Could a managed service, a scope cut, a sequencing change or reusing another team's platform get most of the outcome without new headcount? Frugality applies to plans too.

### 3. Presenting risk to executives
- **Lead with the bottom line.** First paragraph: the decision you need, your recommendation, and the main risk. Executives often read the start most carefully.
- **Quantify risk.** Likelihood, impact (customers, revenue, compliance), time window, and the trigger you are watching. "There is meaningful risk" is noise; "if peak traffic exceeds 1.4x last year, the current database tier saturates; probability moderate given growth trend; impact would be checkout errors for some customers during peak" is signal.
- **Separate facts, estimates and opinions.** Mark confidence. Executives trust engineers who say "we don't know yet; we will know by March after the load test".
- **Bring a mitigation and an ask.** Each major risk has a mitigation, an owner, a cost and a decision for leadership (accept, fund the mitigation, or change scope).
- **No surprises.** Bad news travels early. Pre-read with key stakeholders so the review is about the decision, not about shock.
- **Answer the question asked.** In a review, give the direct answer first, then context. If you don't know, say so and follow up with a date.

### Planning-doc checklist
Last year vs goals with misses explained; measurable goals separating inputs and outputs; KTLO baseline visible; initiatives with outcomes; headcount options with tradeoffs; ramp time accounted for; risks quantified with mitigations and asks; what we will not do; FAQ.

## Analogy
An operating plan is a ship captain's voyage plan for the owners: destination, route, crew needed, supplies, known storms and what will be left behind if the hold is full. The owners decide whether to fund the bigger crew or accept the longer route; the captain's job is an honest chart.

What it does NOT cover: a voyage has one destination; an annual plan has many competing goals with shifting priorities, and it is revised mid-year as new information arrives.

## Worked Example
Excerpt from a planning narrative section on platform reliability:

```text
Bottom line: We recommend funding Option B (+4 engineers) for
  multi-region failover. Without it, a full regional event during peak
  would leave checkout degraded until the region recovers.

Last year: availability goal 99.95% met (99.96%); 2 of 3 Sev-1s were
  regional dependency failures; recovery took 3h and 5h.

Options
  A  Current headcount: ship read-only failover (Q4). Writes still
     region-bound. Residual risk: high during peak.
  B  +4 engineers (hire by Q1, productive Q2): active-passive failover
     for writes by Q3, before peak. Recovery objective < 30 min.
  C  -2 engineers: pause failover; accept current risk; reallocate
     to feature work.
  Cheaper alternative considered: managed global database option.
     Covers 70% of write paths; remaining 30% need redesign. Folded
     into Option B; reduces ask from +6 to +4.

Risks
  R1 Hiring slips one quarter -> failover lands after peak.
     Mitigation: borrow 2 engineers from platform team for Q2 (agreed).
  R2 Dependency team's API change not ready. Confidence: medium.
     Decision point: April design review.
Not doing: new reporting UI (deferred to next year).
```

## Common Misconceptions
- "Planning is a manager's job." Principals supply the technical truth that makes plans realistic.
- "Ask for more headcount than needed and negotiate down." It erodes trust; show honest options and tradeoffs.
- "Executives want optimism." They want accurate confidence levels and early warning.
- "Tech debt speaks for itself." It must be framed as risk, cost or velocity in the same terms as features.
- "More detail is more credible." Lead with the decision and the bottom line; put depth in appendices and FAQ.

## Socratic Check
1. A VP asks in a review, "Will this ship before peak?" You are about 60% confident. How do you answer?
<details><summary>Answer</summary>Answer directly with confidence and the drivers: "Probably, about 60%. The main risk is hiring; if the two roles are filled by end of Q1 we're on track. We have a mitigation (borrowed engineers) and will know by the April design review. If we miss, the fallback is read-only failover, which leaves write risk during peak." Then offer the decision: accept, fund the mitigation, or reduce scope.</details>

2. Your org's plan assumes all 40 engineers work on new initiatives. Why is that wrong and how do you fix the narrative?
<details><summary>Answer</summary>It ignores keep-the-lights-on work (on-call, maintenance, security patches, compliance, support), which often takes a large share of capacity, plus ramp-up for new hires. Measure the real baseline from last year's data, show it explicitly, and plan initiatives against the remaining capacity, with options for what to drop if the baseline grows.</details>

---

## Quick Summary
- Planning narratives show last year honestly, set measurable owned goals, and make keep-the-lights-on work visible.
- Present headcount as options tied to outcomes, with ramp time and cheaper alternatives considered.
- Lead with the bottom line; quantify risks with likelihood, impact, mitigation, owner and the decision you need.
- Separate facts from estimates, state confidence, and deliver bad news early.
- The principal's role is technical truth that lets leaders make real tradeoffs.

## Next Steps
- Practise: `/learn:practice Operating Plans & Executive Communication`
- Quiz: `/learn:quiz Operating Plans & Executive Communication`
