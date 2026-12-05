# Setting Technical Direction for a Team — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L6 → L7: Staff Developer, Technical Leadership → Setting Technical Direction for a Team
> **Level:** intermediate

---

## Positioning
At L6 (Senior) you own a project: you pick a good design for the thing in front of you and ship it. At L7 (Staff) you are expected to decide where the *team's* codebase and systems should be in 12-24 months, explain why in writing, and steer a stream of individual projects toward that picture. The bar is not having opinions; it is producing a direction other developers can apply without asking you, and making technical debt a deliberate, budgeted choice rather than background noise.

## Core Mechanism

### 1. A technical vision is a destination plus constraints, not a feature list
- **Start from the merchant and the business.** What will the team's area need to support in two years: more merchants, larger shops, new surfaces (checkout extensions, POS, apps), peak-season traffic? A vision that does not connect to those outcomes reads as a refactoring wish list.
- **Describe the end state concretely.** "Order editing lives behind one component boundary with a public interface; no other component reads its tables directly; flash-sale write load is isolated from admin reads." A reader should be able to tell whether a given PR moves toward or away from it.
- **State principles that settle recurring arguments.** Three to five short, opinionated statements: "Prefer extending the existing component over adding a new service." "New background work must be idempotent and resumable." "We do not add new dependencies on another component's private constants." Principles are useful only if a reasonable team could choose the opposite.
- **Name what you are not doing.** Explicit non-goals stop the vision from expanding into everything.
- **Keep it short and living.** One to three pages, reviewed with the team, revisited each quarter. A direction nobody reads does not direct anything.

### 2. From vision to sequenced work
- **Current state → target state → steps.** Map the gap honestly: where boundaries leak, which tests are slow or flaky, which jobs are not idempotent, which code paths fell over last Black Friday/Cyber Monday (BFCM).
- **Sequence for value and risk.** Each step should be shippable, deliver something on its own, and reduce risk for the next. Avoid a "big rewrite" that pays off only at the end; a modular monolith rewards incremental boundary-tightening (for example, packwerk-style dependency checks moved from warnings to enforced, one package at a time).
- **Attach it to product work.** The cheapest time to improve a module is when a feature already requires touching it. A staff developer shapes upcoming product projects so that each one leaves its area closer to the target.
- **Make progress visible.** Pick a few indicators: boundary violations remaining, p99 latency of a hot path, test-suite time, pages per month for the team. Report them in your regular updates.

### 3. Paying down technical debt deliberately
- **Classify debt by cost, not by ugliness.** Useful questions: How often does it slow us down (interest rate)? What is the blast radius if it fails (risk)? Is it on the path of upcoming work (timing)? Ugly but stable code that nobody touches often has near-zero interest.
- **Deliberate vs accidental debt.** Taking a shortcut to hit a launch can be correct, if it is written down with the repayment trigger ("before we onboard shops above X orders/minute" or "before next peak season").
- **Budget it explicitly.** Common patterns: a standing share of team capacity, debt items attached to the product projects that touch the same code, or a dedicated hardening period before peak season. The mechanism matters less than the fact that product and engineering agreed on it.
- **Track it like product work.** A debt register with owner, interest estimate, trigger and the smallest next step. Without that, "we should clean this up" lives forever in chat threads.
- **Delete things.** Removing dead feature flags, unused endpoints and abandoned experiments is often the highest-return debt work there is.

### Direction-doc checklist
Merchant/business context; current state with evidence; target state; 3-5 principles; non-goals; sequenced steps with owners; debt register summary; indicators of progress; review date.

## Analogy
Setting technical direction is like a city planning department. It does not lay every brick; it publishes a zoning plan so that hundreds of independent builders produce a coherent city. Paying down debt is road maintenance: you fix the potholes on the busiest routes first, and you schedule the work before the holiday traffic, not during it.

What it does NOT cover: a city plan is backed by legal authority. A staff developer's direction usually is not; it works only because the team finds it convincing and useful, so writing and consultation carry the weight that zoning law does in the analogy.

## Worked Example
A team owns the order-editing area inside a large Rails modular monolith. Last peak season, edits on very large shops caused slow admin pages and lock contention, and three other components read order-editing tables directly.

Direction-doc excerpt:

```text
Order Editing: 18-month technical direction (draft for team review)

Why now
  - Merchants editing orders during flash sales saw slow admin pages last peak
  - 3 components query our tables directly; every schema change needs 3 teams

Target state
  - Order editing is a single component with a documented public interface
  - Zero direct table access from other components (enforced dependency check)
  - Edit operations are background jobs: idempotent, resumable, observable

Principles
  1. Extend the component; do not create a new service for this
  2. Other components depend on our public API, never on our models
  3. Every new write path ships with a load test at peak-like volume

Non-goals
  - Rewriting the order model itself
  - Changing the merchant-facing editing UI

Sequence
  Q1  Publish public interface; migrate the smallest consumer (with its team)
  Q2  Move edit application to idempotent jobs behind a feature flag
  Q3  Migrate remaining consumers; turn dependency check to "enforced"
  Pre-peak  Load test at 3x last year's peak; fix the top 2 bottlenecks

Debt register (top 3 of 11)
  D1  Direct table reads by Fulfilment   interest: high  trigger: Q1
  D2  Synchronous edit path              interest: high  trigger: before peak
  D3  Legacy CSV export code             interest: low   leave; revisit in 12 months

Indicators: boundary violations (31 -> 0), p99 edit latency, pages/month
```

Note how D3 is consciously left alone: deliberate debt management includes choosing not to fix things.

## Common Misconceptions
- "Technical direction means choosing the frameworks." Tools are a small part; boundaries, principles and sequencing matter more.
- "A vision should be ambitious and complete." A vision that cannot be broken into shippable steps stalls after the first quarter.
- "All tech debt is bad." Some debt is a good trade; the problem is untracked debt with no repayment trigger.
- "We need a dedicated quarter to fix debt." Dedicated time helps, but attaching debt work to product projects that touch the same code usually delivers more.
- "The staff developer writes it alone." A direction written without the team's input is rarely followed; draft, review asynchronously, and revise.

## Socratic Check
1. Your team wants to spend a full quarter rewriting a messy module that has had no incidents and is touched about twice a year. Product wants a new merchant feature that touches a different, flaky module. How do you decide?
<details><summary>Answer</summary>Compare interest, not ugliness. The messy-but-stable module has low interest (rarely touched, no incidents), so a rewrite has low return. The flaky module is on the path of planned work, so improving it alongside the feature pays twice: the feature ships more safely, and future work gets cheaper. Record the messy module in the debt register with a trigger for revisiting it.</details>

2. How can you tell whether a stated principle is actually useful?
<details><summary>Answer</summary>A useful principle settles a real recurring disagreement and a reasonable team could choose its opposite. "Write good code" fails that test; "prefer extending the existing component over introducing a new service" passes, because it rules out a plausible alternative and lets developers decide without escalating.</details>

---

## Quick Summary
- A technical vision is a concrete target state tied to merchant and business needs, plus a few principles and explicit non-goals.
- Turn it into a sequence of small, independently valuable steps, ideally attached to planned product work.
- Treat technical debt by interest rate, risk and timing; record deliberate debt with a repayment trigger.
- Budget debt work explicitly and make progress visible with a handful of indicators.
- Write it down, review it with the team, and revisit it regularly.

## Next Steps
- Practise: `/learn:practice Setting Technical Direction for a Team`
- Quiz: `/learn:quiz Setting Technical Direction for a Team`
