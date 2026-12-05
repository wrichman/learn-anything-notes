# Feature Design Docs — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L4 → L5: SDE II, Owning Features → Feature Design Docs
> **Level:** beginner

---

## Positioning
At L4 you usually implement from a design someone else wrote, and you may contribute a section. At L5 you are expected to write the design document for a feature you own end to end: state the problem and requirements clearly, set tenets, compare real options, make a recommendation, and run it through review with your team and senior engineers. The bar is not a long document; it is a document that lets reviewers find the weak spots before the code does.

## Core Mechanism

### 1. Requirements and tenets
- **Start with the problem and the customer.** One paragraph: who has the problem, what they do today, why it matters now. If you cannot write this, you are not ready to design.
- **Separate functional from non-functional requirements.** Functional: what the feature does ("customers can schedule a delivery window"). Non-functional: latency, availability, throughput, durability, security, cost, and operability targets with numbers ("p99 < 200 ms at 2k TPS, 99.9% monthly availability").
- **Write out of scope explicitly.** Non-goals prevent scope creep in review and make tradeoffs legible ("we will not support recurring windows in v1").
- **Tenets are short principles that settle disagreements.** Amazon teams commonly write tenets at the top of docs: "Unless you know better ones" is a phrase often attached to them, signalling they can be challenged. Good tenets are specific enough to rule something out: "Checkout latency beats delivery-window precision" decides real tradeoffs; "We value quality" decides nothing.

### 2. Options and tradeoffs
- **Show at least two real options, plus "do nothing" when relevant.** A doc with one option is a decision memo pretending to be a design. Reviewers trust a recommendation more when they can see what was rejected and why.
- **Compare on the dimensions your requirements named.** A table with options as columns and criteria as rows (latency, complexity, cost, migration risk, operational load, time to deliver) makes the tradeoff visible.
- **Classify the decision as a one-way or two-way door.** Amazon publicly describes this distinction: two-way doors are reversible and should be decided quickly by small groups; one-way doors (data formats, public APIs, partition keys) deserve more care. Say which parts of your design are which.
- **Cover the unhappy paths.** Dependency failures, retries and idempotency, data migration, rollout and rollback, security (authentication, authorisation, data classification), and what you will measure after launch.

### 3. Getting review
- **Pick reviewers deliberately.** Your team for correctness and fit; a senior or principal engineer for architecture and risk; owners of dependencies you call or change; security when data or permissions change.
- **Send it early and say what feedback you want.** "Mainly looking for feedback on option B's consistency model" gets better comments than "please review".
- **Run the review as a reading session.** Many Amazon teams publicly describe reading the document silently at the start of the meeting, then discussing. Keep the doc self-contained so this works.
- **Close the loop.** Record decisions and open questions in the doc, update it, and note who approved. A design doc is a living artifact until launch, then a historical record.

### Design-doc skeleton
Context and problem; tenets; requirements (functional, non-functional with numbers); non-goals; proposed design; alternatives and comparison; failure modes and operations; security; rollout, migration and rollback; metrics; open questions.

## Analogy
A design doc is an architect's plan reviewed before construction. It is cheap to move a wall on paper and expensive once concrete is poured. Tenets are the building code agreed in advance, so arguments about a particular wall can be settled by reference rather than by whoever argues loudest.

What it does NOT cover: buildings are rarely changed after completion, while software designs are expected to evolve. Many parts of a design are two-way doors; the doc should spend its care on the irreversible parts, not freeze everything.

## Worked Example
Feature: let customers choose a 2-hour delivery window at checkout.

Excerpt:

```text
Tenets (unless you know better ones)
  T1 Checkout must never fail because window selection fails; fall back to "standard delivery".
  T2 Do not promise a window we cannot honour; under-offer rather than over-promise.

Non-functional requirements
  GetWindows p99 < 150 ms at 3k TPS peak; 99.95% availability; windows fresh within 5 min.

Options
                    A: compute on request        B: precompute every 5 min to cache
  Latency           p99 ~400 ms (capacity calls) p99 ~20 ms (cache read)
  Freshness         exact                        up to 5 min stale
  Failure mode      capacity svc down -> no      cache serves last good set (T1)
                    windows offered
  Complexity        low                          medium (scheduler, cache, invalidation)
  Door type         two-way                      two-way

Recommendation: B. Meets latency and T1. Staleness risk handled by T2: reserve the window
at order placement and fall back to standard delivery if the reservation fails.
Open question for reviewers: is 5 min staleness acceptable to the capacity team?
```

## Common Misconceptions
- "A design doc should describe the solution in detail." It should justify the solution; reviewers need the problem, constraints and rejected alternatives more than class diagrams.
- "Tenets are values statements." Useful tenets are specific enough to break ties.
- "Listing one option is efficient." Without alternatives, reviewers cannot tell whether you considered the obvious ones.
- "Review is a gate to pass." Review is how you find mistakes cheaply; asking pointed questions gets better feedback.
- "Every decision needs a full doc." Two-way-door decisions should move fast; save heavy process for irreversible choices.

## Socratic Check
1. Your doc's tenet says "Be highly available." A reviewer calls it useless. Why, and how would you rewrite it?
<details><summary>Answer</summary>It does not settle any tradeoff because everyone agrees with it. Rewrite it so it chooses between real alternatives, e.g. "Prefer serving slightly stale windows over failing checkout" or "Availability of checkout beats freshness of delivery windows". That tenet now resolves the caching debate.</details>

2. Which parts of the delivery-window design are one-way doors, and what does that mean for the review?
<details><summary>Answer</summary>The cache, refresh interval and compute strategy are two-way doors: changeable later. The API contract exposed to checkout and any stored reservation format are closer to one-way doors because other teams and persisted data will depend on them. The review should spend most of its attention on those contracts and the reservation semantics.</details>

---

## Quick Summary
- Start with the customer problem, numbered requirements and explicit non-goals.
- Tenets are specific, challengeable principles that settle disagreements.
- Compare at least two real options against your stated criteria; mark one-way vs two-way doors.
- Cover failure modes, security, rollout and rollback.
- Choose reviewers on purpose, ask for specific feedback, record decisions.

## Next Steps
- Practise: `/learn:practice Feature Design Docs`
- Quiz: `/learn:quiz Feature Design Docs`
