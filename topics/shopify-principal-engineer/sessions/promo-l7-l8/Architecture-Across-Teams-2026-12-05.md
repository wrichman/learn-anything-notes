# Architecture Across Teams — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L7 → L8: Senior Staff Developer, Multi-Team Impact → Architecture Across Teams
> **Level:** intermediate

---

## Positioning
At L7 you set direction for one team's area and negotiate its edges with neighbours. At L8 you shape how several teams' areas fit together: where domain boundaries sit, which capabilities become shared platforms, and how a large codebase moves from its current shape to a better one without stopping product work. In a large Rails modular monolith (the architecture Shopify has publicly described, with components and dependency checking via the open-source tool packwerk), most of this work is about boundaries inside one codebase rather than about splitting services.

## Core Mechanism

### 1. Domain boundaries
- **Draw boundaries around business capabilities.** Checkout, orders, inventory, shipping, tax, discounts: each is a domain with its own language, rules and rate of change. A good boundary keeps things that change together inside, and things that change for different reasons apart.
- **Align boundaries with ownership.** Each component should have one owning team. Shared ownership usually means no ownership; a component touched by four teams with no owner accumulates coupling fastest.
- **Make dependencies explicit and directional.** Components expose a small public interface; everything else is private. Dependency direction should follow the domain (e.g. checkout depends on tax, never the reverse). Cycles are a design smell.
- **Enforce, don't just document.** Static checks on component dependencies and privacy (the packwerk approach) turn architecture from a diagram into something CI can verify. New violations fail the build; existing ones are recorded and burned down.
- **A modular monolith first.** Clean boundaries inside one deployable keep refactoring cheap. Extract a separate service only when there is a concrete reason: very different scaling or availability needs, a different runtime, or genuine team independence that the monolith blocks.

### 2. Shared platforms
- **Platforms should come from repeated need, not anticipation.** When three or more teams solve the same problem differently (background job patterns, feature flagging, rate limiting, event publishing), a shared platform can pay off. Building one for a single consumer usually produces the wrong abstraction.
- **Treat the platform as a product.** Named owner, documented interface, support channel, roadmap, and adoption measured by consumers choosing it, not by mandate alone.
- **Paved roads, not walls.** Make the platform path the easiest path (generators, defaults, docs) while allowing justified exceptions.
- **Watch the coupling cost.** A shared platform is a dependency for every consumer. Keep its interface narrow and stable, version or deprecate carefully, and avoid letting consumer-specific logic leak in.

### 3. Migration paths
- **Never plan a big-bang migration.** Use the strangler-fig approach: introduce the new interface, route one consumer at a time through it, keep the old path working, then delete it.
- **Expand → migrate → contract.** Add the new interface or schema (expand), move consumers and backfill data (migrate), then remove the old path (contract). Each step is independently shippable and reversible.
- **Sequence by risk and value.** Start with a small, friendly consumer to prove the path; avoid peak season for the riskiest moves; leave the hardest consumer until the tooling is mature.
- **Make progress measurable.** Count remaining boundary violations, consumers on the old path, or calls to the old interface. A burn-down chart keeps multi-team migrations from stalling at 80%.
- **Fund the last 20%.** Migrations commonly stall when the remaining consumers have no incentive to move. Plan for it: the platform team does the migration for them, or a deadline is agreed at leadership level.

### Cross-team architecture checklist
Boundaries around business capabilities; one owner per component; explicit public interfaces; enforced dependency direction; platform justified by repeated need; migration as expand/migrate/contract; first consumer chosen; progress metric; plan for the long tail; peak-season dates avoided.

## Analogy
A modular monolith with enforced boundaries is like an apartment building: one structure, shared foundations and utilities, but every apartment has a door and its own key. Neighbours interact through the hallway (public interfaces), not by knocking holes in walls. Extracting a service is moving a family into a separate house: sometimes right, but expensive, and it does not fix a family that had no walls to begin with.

What it does NOT cover: apartments do not change shape. Domains do; a boundary that was right three years ago may need to move, which is why migration paths matter as much as the initial design.

## Worked Example
Shipping-rate logic is spread across checkout, orders and a "shipping" component. Four teams change it; peak-season incidents were caused by inconsistent rate calculations.

```text
Proposal: consolidate shipping rates behind one component boundary

Current state (from dependency checker)
  Checkout -> shipping private constants      62 violations
  Orders   -> shipping models (direct reads)  41 violations
  Shipping -> checkout (cycle!)               9 violations
  Owners: shipping component has no single owning team

Target
  Shipping Rates component, owned by Delivery team
  Public interface: ShippingRates.quote(cart_snapshot) -> RateQuote
  Dependency direction: Checkout -> Shipping Rates; Orders -> Shipping Rates
  Cycle removed: shipping receives a cart snapshot instead of calling checkout

Migration (expand -> migrate -> contract)
  M1 expand   add public interface + snapshot type, behind flag          (Delivery)
  M2 migrate  Orders read path (small, friendly consumer)               (Orders + Delivery pair)
  M3 migrate  Checkout quote path at 1% -> 10% -> 100%, after peak        (Checkout)
  M4 contract delete private access; dependency check to "enforced"     (Delivery)
  Metric: violations 112 -> 0; old-path calls/day

Rejected: extract a shipping-rates service now. Same boundary work is
needed first; a network hop adds latency on the checkout path at peak.
Revisit if rates need independent scaling or a different runtime.
```

## Common Misconceptions
- "Good architecture means microservices." Boundaries matter more than deployment units; a well-modularised monolith is often simpler and faster to change.
- "Writing the architecture diagram is enough." Without enforcement in CI, boundaries erode with every deadline.
- "Shared platforms should be built early to avoid duplication." Premature platforms encode the wrong abstraction; wait for repeated, concrete need.
- "A migration is done when the new path works." It is done when the old path is deleted and the boundary is enforced.
- "Mandates will finish a stalled migration." Mandates help, but the long tail usually needs funded help or tooling that makes moving cheap.

## Socratic Check
1. Two teams both depend on each other's components and every change needs coordination. One proposes extracting both into separate services. What do you suggest?
<details><summary>Answer</summary>Extraction would turn an in-process cycle into a network cycle: slower, harder to deploy and still coupled. First find why the cycle exists (usually a misplaced responsibility or a missing shared concept), move that responsibility so dependencies point one way, define narrow public interfaces, and enforce them. Revisit extraction only if a concrete scaling or independence need remains afterwards.</details>

2. A platform migration has moved 17 of 20 consumers in six months, and the last three have stalled for a quarter. What do you do?
<details><summary>Answer</summary>Find out why each is stuck: no incentive, high effort, or a missing platform capability. Options: the platform team migrates them directly, add the missing capability, provide tooling (codemods), or agree on a leadership-backed deadline. Meanwhile keep the old path's cost visible, because running two paths indefinitely is the most expensive outcome.</details>

---

## Quick Summary
- Draw boundaries around business capabilities with one owner each, explicit public interfaces and one-way dependencies.
- Enforce boundaries in CI; burn down existing violations deliberately.
- Prefer a modular monolith; extract services only for concrete scaling, runtime or independence needs.
- Build shared platforms from repeated need and run them as products.
- Migrate incrementally with expand/migrate/contract, measure progress, and plan for the long tail.

## Next Steps
- Practise: `/learn:practice Architecture Across Teams`
- Quiz: `/learn:quiz Architecture Across Teams`
