# Org-Wide Architecture Decisions — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 64 → 65: Principal SDE, Setting Direction → Org-Wide Architecture Decisions
> **Level:** intermediate

---

## Positioning
At 64 you own the architecture of a large system; at 65 you shape decisions that bind many teams: shared platforms, cross-service contracts, whether to build or adopt. Principals are judged on whether those decisions hold up years later and whether the org actually follows them.

## Core Mechanism

### Classify the decision first
- **One-way vs two-way doors.** Reversible decisions (an internal library choice behind an interface) should be made fast and locally. Irreversible or expensive-to-reverse ones (public API shape, data model, storage engine, tenancy model, a multi-year vendor commitment) deserve a formal review.
- **Blast radius.** How many teams, services, customers or compliance boundaries does it touch? Org-wide decisions are those where inconsistency itself is costly (e.g. three different auth stacks).

### Running an architecture review
Many Microsoft orgs have a standing architecture or design review forum. Whether formal or not, a good review has:
1. **A written proposal circulated in advance** (typically several days). Reviewers read before the meeting; the meeting is for discussion, not presentation.
2. **Explicit decision criteria** agreed up front: reliability/SLO impact, security and compliance, COGS, operability (on-call load, deployment safety), migration cost, team skills, time to value.
3. **Real alternatives**, including "do nothing" and the strongest version of the option you do not favor.
4. **Named decision-maker and consulted parties.** Use a model like RACI or DACI so it is clear who decides and who only advises. Consensus is not required; informed consent usually is.
5. **An Architecture Decision Record (ADR)**: context, decision, alternatives, consequences, status, and the conditions that would cause revisiting. Store it where engineers will find it (the repo or the team wiki).
6. **Follow-through**: owners for migration, a deprecation timeline for the losing option, and a check-in date.

As a reviewer, your job is to raise the quality of the decision, not to win it: ask for failure modes, scale limits, the rollback plan, and who gets paged.

### Build vs. buy (vs. adopt)
Inside Microsoft, "buy" often means **adopt an existing first-party platform** (an Azure service or a shared internal platform) rather than purchasing from a vendor; third-party commercial or open-source software is also an option, subject to procurement, licensing review and supply-chain security requirements.

Evaluate with total cost of ownership over the system's life, not initial effort:
- **Strategic differentiation.** Build what makes your product distinctive; adopt commodity capabilities (queues, identity, config, observability).
- **Total cost**: build cost + on-call + security patching + compliance certifications + upgrades + the engineers who can never leave the team.
- **Fit gap**: how much of the requirement does the existing option meet, and can the gap be closed by contributing upstream or by a thin adapter?
- **Control and roadmap risk**: does the platform's roadmap align with yours? What is the escalation path if it does not?
- **Compliance and sovereignty**: data residency, sovereign/government cloud availability, certifications. A platform not available in a cloud you must ship to can be disqualifying.
- **Exit cost**: put an abstraction where lock-in would hurt, but do not over-abstract commodity services.

Failure modes to watch: "not invented here" building, and the opposite, adopting a platform that cannot meet your SLO and then building a shadow version around it.

## Analogy
Org-wide architecture decisions are like setting a country's rail gauge. Picking a gauge is not hard; living with incompatible gauges for a century is. The value is in everyone agreeing, and changing later is enormously expensive.

What it does not cover: rail gauge is a pure standard with no build-vs-buy dimension and little ongoing operational cost. Software choices carry continuous run costs, and some decisions really should be left to teams locally.

## Worked Example
Four teams in a Microsoft 365-adjacent org each run their own feature-flag system. Two incidents last semester came from flags behaving differently between services. You propose consolidation.

**ADR excerpt**
```markdown
# ADR-017: Standardize on shared feature-flag/config platform
Status: Accepted (2026-11-20)  Decider: Org architecture review (chair: Partner Eng Mgr)
Consulted: 4 owning teams, security architect, SRE lead

## Context
- 4 bespoke flag systems; 2 Sev2s in last semester from inconsistent evaluation
- Each system costs ~1-2 engineers/yr in maintenance and on-call
- Compliance requires audit trail for flag changes in production

## Options
A. Build an org-owned flag service      - full control; ~6 eng-yrs to parity; we own on-call
B. Adopt existing first-party platform  - meets ~85% of reqs; audit + safe rollout built in;
                                          gaps: per-tenant targeting rules
C. Do nothing                           - inconsistency and duplicate cost persist

## Decision
B, with a thin client wrapper for per-tenant targeting; contribute targeting feature upstream.

## Consequences
+ One audit trail; flag changes follow ring-based rollout
- Dependency on platform team's SLO; escalation path agreed with their lead
- Migration: 2 semesters; legacy systems read-only by <date>, deleted by <date>

## Revisit if
Platform SLO misses ours for 2 consecutive months, or targeting contribution is rejected.
```

## Common Misconceptions
- **"Every important decision needs the full review board."** Reversible decisions should move fast; over-reviewing kills velocity and teaches teams to route around you.
- **"Buying is always cheaper."** Integration, fit gaps and dependency risk are real costs; the comparison must be lifetime TCO.
- **"Building gives us control, so it's safer."** You also own security patching, compliance and on-call forever.
- **"A decision is made when the meeting ends."** It is made when there is an ADR, owners, and a deprecation date for the losing option.
- **"Principals should win architecture debates."** They should improve the decision and make it stick, even if the final choice is someone else's proposal.

## Socratic Check
1. A team proposes building its own distributed cache because the shared platform's p99 latency is 3 ms over their budget. What do you ask before agreeing or disagreeing?
<details><summary>Answer</summary>
Is the latency budget real (customer-facing SLO) or inherited? Can the gap be closed by configuration, a client-side tier, or a request to the platform team? What is the lifetime cost of owning a cache (on-call, patching, capacity, compliance)? How many other teams have the same need, which might justify improving the platform for everyone? What is the exit plan if the platform improves? Only then compare options.
</details>

2. The review chose option B, but six months later one team is still on its legacy system. What went wrong and what do you do?
<details><summary>Answer</summary>
Likely missing follow-through: no funded migration owner, no deprecation date, or that team's concern was never resolved. Find out whether there is a real blocker (feature gap, staffing) or just priority. Resolve the blocker or escalate through the decider with the cost of running two systems, and get the migration into the team's planning.
</details>

---

## Quick Summary
- Classify decisions by reversibility and blast radius; review only the expensive ones formally.
- Good reviews have pre-read proposals, explicit criteria, real alternatives and a named decider.
- Record decisions in ADRs with consequences and revisit triggers.
- Build vs. buy is a lifetime-TCO and differentiation question; inside Microsoft "buy" often means adopting a first-party platform.
- Decisions only count once the losing option has a deprecation plan.

## Next Steps
- Practise: `/learn:practice Org-Wide Architecture Decisions`
- Quiz: `/learn:quiz Org-Wide Architecture Decisions`
