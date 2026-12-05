# Multi-Year Technical Strategy & Tenets — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L6 → L7: Principal SDE, Org-Wide Direction → Multi-Year Technical Strategy & Tenets
> **Level:** advanced

---

## Positioning
At L6 you own the technical direction of a team or a few closely related systems, usually over a year or so. At L7 (Principal) you are expected to set direction across an organization for several years: deciding what the architecture should become, what order to get there in, and what principles let dozens of engineers make consistent decisions without asking you. Amazon's publicly published Principal Engineering Tenets describe this role with phrases such as "Have resounding impact", "Illuminate and clarify" and "Respect what came before". The output is not a single design; it is a written strategy with tenets, a sequenced roadmap, and explicit bets.

## Core Mechanism

### 1. Writing tenets
- **What a tenet is.** A short statement of belief that guides decisions when reasonable people disagree. Amazon teams commonly open documents with tenets, often noting "unless you know better ones", to make the decision criteria explicit and debatable.
- **Good tenets take a side.** "We value reliability" decides nothing. "We prefer a slower feature launch to a new single point of failure in the order path" decides real tradeoffs. Test: could a sensible team hold the opposite tenet? If not, it is a platitude.
- **Good tenets are few and ordered.** Three to six tenets, ranked so that when two conflict the higher one wins.
- **Tenets are for others.** They let teams you will never meet make the decision you would have made. If engineers still need to ask you, the tenet is too vague.
- **Tenets change, but deliberately.** Revisit them when the business changes; do not quietly ignore them.

### 2. Multi-year roadmaps
- **Start from a future state and a current state, both written down.** The future state describes the architecture and its properties in 2-3 years ("any team can launch a new marketplace region in a week with no changes to the core order service"). The current state names the honest constraints, including tech debt and team topology.
- **Work backwards to milestones that deliver value on their own.** Each phase should be worth doing even if the strategy is later abandoned. A roadmap of three years of plumbing with value only at the end will be cancelled at the first reprioritization.
- **Name what you will stop doing.** Strategy is choice; a roadmap that adds work without retiring anything is a wish list.
- **Respect what came before.** Existing systems encode lessons. Migrations should explain why the old design made sense and what changed, which also earns the trust of the teams that built it.
- **Make it legible.** A six-page narrative with tenets, current state, future state, phases, risks and FAQs is the common format. Diagrams supplement it; they do not replace it.

### 3. Sequencing bets
- **Classify work by uncertainty and reversibility.** Cheap, reversible experiments go early to buy information. Expensive, hard-to-reverse commitments (data model changes, public APIs, vendor contracts) wait until the experiments reduce uncertainty.
- **Sequence for dependencies and learning.** Do the work that unblocks the most teams, or that tests the riskiest assumption, first.
- **Each bet has a kill criterion.** "If the pilot team's p99 does not drop below 200 ms by end of Q2, we stop and revert to plan B." Without kill criteria, bets become sunk costs.
- **Portfolio, not single path.** Mix a core bet with one or two hedges. Principal engineers are judged on the org's outcome, not on whether their favourite design won.

### Strategy-document checklist
Tenets (ranked, opinionated); current state with honest constraints; future state with measurable properties; phases that each deliver value; what stops; bets with kill criteria; risks; FAQ including "why not" for main alternatives.

## Analogy
A technical strategy is city planning. Tenets are the zoning code: they let thousands of builders make local decisions consistent with the plan. The roadmap is the order in which roads, water and transit are built so each neighbourhood is livable as it opens, not only when the whole city is finished.

What it does NOT cover: cities change over decades with political processes; software strategies must adapt within quarters as the business and technology shift, so kill criteria and revisits matter more.

## Worked Example
Strategy excerpt for an organization running a large order-processing platform:

```text
Tenets (unless you know better ones), in priority order
  1. Customer orders must never be lost; we accept delay over loss.
  2. Teams own their data; no service reads another service's database.
  3. We prefer cell-based isolation to bigger shared fleets, even at
     higher unit cost, until blast radius is under 5% of customers.
  4. Prefer managed services unless a measured need justifies owning it.

Future state (3 years): order path split into cells; each cell independently
  deployable; a regional event cannot affect more than 1 cell.

Phases
  P1 (2 quarters): Remove shared-database reads (tenet 2). Value: schema
    changes no longer need 6-team coordination. Reversible.
  P2 (2 quarters): Pilot 2 cells for 5% of traffic. Kill criterion: if cell
    routing adds > 15 ms p99 or ops load per cell is > 1.5x, stop at P1.
  P3 (4 quarters): Migrate remaining traffic cell by cell.
  Stop doing: bespoke per-team deployment pipelines (adopt shared one).

Bets: core = cells; hedge = vertical scaling of current fleet kept viable
  through P2 in case the pilot fails.
```

Note the tenet ordering: if cells (3) ever risked losing orders (1), tenet 1 wins.

## Common Misconceptions
- "Strategy is a diagram of the target architecture." The target is only one part; sequencing, tradeoffs and what you stop are the strategy.
- "Tenets should be uncontroversial so everyone agrees." Uncontroversial tenets decide nothing.
- "A Principal sets direction by approving every design." That does not scale; tenets and mechanisms do.
- "Long roadmaps should be fixed so teams can plan." They should have committed near-term phases and explicit decision points later.
- "Legacy systems are mistakes to be replaced." They usually reflect sensible past constraints; respect them and explain what changed.

## Socratic Check
1. A draft tenet reads "We build secure, scalable, high-quality systems." Why is it weak, and how would you rewrite it?
<details><summary>Answer</summary>No reasonable team would claim the opposite, so it resolves no tradeoff. A stronger version takes a side on a real tension, for example "We will delay a launch rather than ship a new public API without an authorization review" or "We choose operational simplicity over a 10% cost saving when the saving requires a new stateful component".</details>

2. Your three-year migration delivers value only in year three. What is the risk and how do you restructure it?
<details><summary>Answer</summary>It is likely to be cancelled or deprioritized before paying off, leaving the org with half-migrated systems. Restructure into phases that each deliver standalone value (for example, removing a coupling that speeds up schema changes), put the riskiest assumption in an early, reversible pilot with a kill criterion, and keep a hedge viable until it is resolved.</details>

---

## Quick Summary
- Tenets are few, ranked and opinionated; they let other teams make the decisions you would make.
- A multi-year strategy states current and future state, phases that each deliver value, and what stops.
- Sequence cheap reversible experiments before expensive irreversible commitments; give each bet a kill criterion.
- Respect what came before; explain what changed.
- The deliverable is a written narrative that the org can execute without you in every meeting.

## Next Steps
- Practise: `/learn:practice Multi-Year Technical Strategy & Tenets`
- Quiz: `/learn:quiz Multi-Year Technical Strategy & Tenets`
