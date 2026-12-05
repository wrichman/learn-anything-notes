# Multi-Year Technical Strategy — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L8 → L9: Principal Developer, Company-Wide Leverage → Multi-Year Technical Strategy
> **Level:** advanced

---

## Positioning
At L8 you shape architecture across a handful of teams for the next few quarters. At L9 you are expected to write the technical strategy that many teams plan against for two to three years: what the platform must become, in what order, and how everyone will know it is working. The bar is not a list of good ideas; it is a diagnosis that leaders agree with, a small number of sequenced bets, and measures that let the company change course early instead of discovering failure in year three.

## Core Mechanism

### 1. The strategy document: diagnosis, guiding policy, coherent actions
- **Diagnosis first.** Name the one or two forces that make the current path unsustainable, with evidence: "checkout latency grows with the number of apps installed per shop", "every new market adds a fork of tax logic", "peak-season capacity work consumes a quarter of platform engineering each year". A diagnosis nobody disputes is the foundation; a diagnosis nobody understands is a slogan.
- **Guiding policy.** A short set of choices that rule things out: "commerce logic stays in the modular monolith; new services only for workloads with different scaling or isolation needs", "all merchant-facing extension points go through versioned public APIs". A policy that rules nothing out is not a policy.
- **Coherent actions.** The concrete programs that follow from the policy, each with an owner, an outcome and a rough cost. Actions should reinforce each other; if two could be cancelled independently with no effect on the other, ask whether both belong.
- **Explicit non-goals.** What the strategy will not do, and which tempting projects it deprioritizes. This is where most of the conflict, and most of the value, lives.
- **Written for asynchronous reading.** In a remote-first company the document must stand on its own for people in other time zones: context, the decision being asked for, and a clear owner for comments.

### 2. Sequencing bets
- **Order by dependency and by learning.** Do first what unblocks other work (a boundary, an API, a data model) and what retires the biggest uncertainty cheaply. A spike or a single-team pilot in quarter one is worth more than a perfect year-two plan.
- **Each phase must pay for itself.** Long migrations get cancelled when budgets tighten. Structure the plan so every phase leaves the system better even if the next phase never happens: a component boundary enforced by dependency checks is useful on its own; half of a rewrite is not.
- **Respect the calendar.** In commerce the peak season (Black Friday / Cyber Monday) is a hard constraint: risky cutovers land well before code-freeze windows, and the plan reserves capacity for peak readiness every year.
- **Portfolio, not a single bet.** Mix "keep the lights on" improvements, a few medium bets with clear payoffs, and at most one or two large bets. Say how much engineering capacity each consumes.
- **Decision points, not just milestones.** At each stage write what you will have learned and what you would do if the answer is bad: continue, change approach, or stop.

### 3. Measuring progress
- **Leading and lagging indicators.** Lagging: merchant-visible outcomes (checkout p99, incident minutes during peak, time to launch in a new market). Leading: things that move earlier and predict them (share of code inside enforced component boundaries, number of callers still on the deprecated path, deploy lead time).
- **Measure adoption and outcome, not activity.** "12 teams attended the migration workshop" is activity. "41% of checkout writes go through the new path, p99 unchanged" is adoption plus outcome.
- **Baselines and targets per phase.** Record today's number before starting; set a target per phase and a review cadence (quarterly is common for multi-year work).
- **Kill criteria.** State in advance the evidence that would make you stop or change the strategy. This makes the strategy safer to approve and harder to turn into a sunk-cost trap.

### Strategy checklist
Diagnosis with evidence; guiding policy that rules things out; three to five coherent actions with owners; non-goals; phased sequence where each phase stands alone; capacity cost; leading and lagging measures with baselines; decision points and kill criteria; review cadence.

## Analogy
A multi-year strategy is a route plan for a long expedition. The diagnosis is where you are and why you cannot stay; the guiding policy is "we go by the river, not over the pass"; the sequence is the camps you set up, each one useful even if the weather turns you back; the measures are your altimeter and supply count.

What it does NOT cover: mountains do not move while you climb, but markets, team structures and leadership priorities do. A technical strategy must be revisited on a cadence, and the route can change without the expedition having failed.

## Worked Example
A principal developer drafts a three-year strategy for checkout extensibility on a commerce platform where third-party apps customize checkout.

```text
Diagnosis
  - Checkout customizations run as unbounded merchant/app scripts; p99 latency
    rises with customization count, and incidents during peak trace to them.
  - Each customization path is bespoke; adding one takes a team ~1 quarter.

Guiding policy
  - Customizations run only through typed, versioned extension points with
    resource limits. No new unbounded execution paths.
  - Commerce logic stays in the monolith's checkout component; extensions are sandboxed.

Coherent actions (owner, rough cost)
  A1 Define extension point contract + resource limits     (platform, 2 devs, 2 qtrs)
  A2 Migrate top 3 customization types to extension points (checkout, 4 devs, 4 qtrs)
  A3 Deprecation program for legacy scripts with app partners (devrel + checkout)
  Non-goals: rewriting checkout as a separate service; supporting arbitrary code.

Sequence and decision points
  Y1 H1  A1 + pilot one customization type with 5 partner apps
         Decision: p99 overhead < 5 ms and partners can port in < 2 weeks? else redesign contract.
  Y1 H2  A2 for types 2-3; freeze before peak season; legacy path still supported
  Y2     A3 announce deprecation window; migration tooling; track remaining callers
  Y3     Remove legacy path after window closes

Measures (baseline -> Y1 -> Y2 -> Y3)
  Leading:  % of customization traffic via extension points   0 -> 25 -> 70 -> 100
  Lagging:  checkout p99 with >5 customizations (ms)           baseline -> -10% -> -30% -> -40%
  Lagging:  peak-season incidents attributed to customizations  baseline -> half -> near zero
  Kill criteria: if pilot partners cannot port without major feature loss, stop A2 and revisit policy.
```

Note that Y1 H1 is useful even if everything after it is cancelled: the contract and pilot reduce risk for the most common customization type.

## Common Misconceptions
- "A strategy is a roadmap." A roadmap lists work; a strategy explains why this work and not other work, and what it rules out.
- "More initiatives make the strategy stronger." Every action you add dilutes capacity and attention; coherence beats coverage.
- "Big rewrites are bold strategy." Plans that only pay off at the end are the most likely to be cancelled halfway; incremental, self-funding phases usually win.
- "If we measure effort, we measure progress." Tickets closed and teams engaged are activity, not outcomes.
- "Once approved, the strategy is fixed." Planned decision points and kill criteria are what make a long plan trustworthy.

## Socratic Check
1. Your draft has seven initiatives, each owned by a different team, and leadership says it "looks like everything we were already doing". What is likely missing?
<details><summary>Answer</summary>A sharp diagnosis and a guiding policy that rules things out. Without them the document becomes a list of existing plans. Cut to the few actions that follow from one diagnosis, name explicit non-goals (including some currently funded work you would stop), and show how the actions reinforce each other.</details>

2. A two-year migration has no merchant-visible benefit until the final cutover. Why is that risky, and how would you restructure it?
<details><summary>Answer</summary>It is likely to be cancelled or deprioritized when budgets or priorities shift, leaving a half-migrated system that is worse than either end state. Restructure into phases that each deliver value on their own (for example, migrate one high-traffic flow end to end first, or enforce a boundary that reduces incidents now), add leading indicators to show progress, and define decision points where stopping is acceptable.</details>

---

## Quick Summary
- A strategy is diagnosis + guiding policy + coherent actions, with explicit non-goals.
- Sequence bets by dependency and by what retires uncertainty first; every phase should pay for itself.
- Plan around hard calendar constraints such as peak season.
- Track leading (adoption) and lagging (merchant outcome) indicators against baselines.
- Build in decision points and kill criteria so the plan can change without losing trust.

## Next Steps
- Practise: `/learn:practice Multi-Year Technical Strategy`
- Quiz: `/learn:quiz Multi-Year Technical Strategy`
