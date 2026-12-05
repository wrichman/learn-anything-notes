# Platform & API Design — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L7 → L8: Senior Staff Developer, Multi-Team Impact → Platform & API Design
> **Level:** intermediate

---

## Positioning
At L7 you design good interfaces inside your team's area. At L8 you design platform surfaces that many teams and, for a commerce platform, many thousands of external app developers build on. Shopify's GraphQL Admin API is publicly versioned on a date-based quarterly schedule, so API mistakes are expensive: once a field ships, partners depend on it for its whole support window. The bar shifts from "does this API serve my feature?" to "will this shape still be right for clients we have never met, can it evolve without breaking them, and is it pleasant to use?"

## Core Mechanism

### 1. GraphQL API design
- **Model the domain, not your database.** Types should reflect concepts merchants and developers recognise (`Order`, `Fulfillment`, `DiscountCode`), not table layouts or internal service boundaries. Internal refactors should not leak into the schema.
- **Design for the client's task.** Start from the queries and mutations real clients will write. A good test: can a typical app task be done in one query without over-fetching or N+1 round trips?
- **Paginate every list.** Use cursor-based connections (`edges`/`nodes`, `pageInfo`, `first`/`after`) for any collection that can grow. Unbounded lists are a reliability and compatibility problem.
- **Mutations as explicit actions.** Prefer specific mutations (`orderCancel`, `fulfillmentCreate`) with a single input object and a payload that returns the changed object plus structured `userErrors` (field path, code, message). Clients can then handle validation failures without parsing strings.
- **Be deliberate about nullability.** Output fields marked non-null are a promise you can never weaken without breaking clients; mark them nullable unless you are sure. Input arguments marked required are a cost for every caller.
- **Protect the platform.** Public GraphQL APIs commonly use query-cost calculation and rate limits (Shopify publicly documents a cost-based rate limit for its GraphQL Admin API) so one client cannot run arbitrarily expensive queries. Design fields so their cost is predictable.

### 2. Versioning and deprecation
- **Know what breaks clients.** Breaking: removing or renaming a field, type or enum value clients match on; changing a field's type; making a non-null output nullable; adding a required input argument; changing semantics silently. Usually safe: adding a new type, a new optional argument, a new nullable output field.
- **Version on a predictable cadence.** Date-based versions (e.g. `2026-01`, `2026-04`) let clients pin a version and upgrade on a schedule. Breaking changes are introduced only in new versions; each version is supported for a published window, after which clients must move.
- **Deprecate before removing.** Mark the field `@deprecated(reason: "Use X instead")`, document the migration, provide the replacement *first*, and give clients at least one full support window to move.
- **Measure who is affected.** Track usage of deprecated fields per client so you can reach out to the heaviest users, rather than discovering breakage after removal.
- **Treat semantic changes as breaking.** Changing what a field means (e.g. a price that now excludes tax) breaks clients even if the schema is identical; introduce a new field instead.

### 3. Developer experience (DX)
- **Consistency beats local cleverness.** Naming conventions (noun + verb mutations, consistent ID formats, consistent money and date types), error shapes and pagination should be identical across the API. A platform team often owns linting rules and review guidelines for this.
- **Docs and examples are part of the API.** Every type and field needs a description; common tasks need runnable examples. Changelogs announce new versions, deprecations and removals.
- **Make the safe path easy.** Idempotency keys or naturally idempotent mutations for retries, clear rate-limit headers or cost information, and sandboxes or development stores for testing.
- **Close the feedback loop.** Watch support questions, forum threads and error rates per field; a confusing field shows up as repeated misuse.

### API review checklist
Domain-shaped types; client task queries written out; pagination on all lists; nullability justified; mutation input/payload/userErrors shape; query cost predictable; naming consistent; deprecation path for anything replaced; docs and examples; usage metrics.

## Analogy
A public API is like the standard dimensions of a power socket. Appliance makers you will never meet build to it; you can add new socket types, but if you change the shape of the existing one, every plug in the world stops fitting. Versioning is publishing a new socket standard with a long transition period while still powering the old one.

What it does NOT cover: sockets change once in decades. APIs evolve every quarter, so the transition discipline (deprecation notices, usage tracking, migration guides) has to be continuous rather than exceptional.

## Worked Example
A team proposes exposing "delivery promises" (estimated delivery dates) to apps. First draft and revision after senior-staff review:

```graphql
# Draft (problems annotated)
type Order {
  deliveryPromiseRows: [DeliveryPromiseRow!]!   # table-shaped name, unbounded list, non-null forever
}
type DeliveryPromiseRow { min_days: Int!, max_days: Int!, carrierInternalId: String! }  # leaks internal id
type Mutation { updatePromise(orderId: ID!, minDays: Int!, maxDays: Int!): Boolean }  # no payload, no errors

# Revised
type Order {
  deliveryPromises(first: Int, after: String): DeliveryPromiseConnection!
}
type DeliveryPromise {
  id: ID!
  earliestDeliveryAt: DateTime        # nullable: some promises have no lower bound
  latestDeliveryAt: DateTime
  source: DeliveryPromiseSource!      # enum: CARRIER, MERCHANT_RULE
}
type Mutation {
  deliveryPromiseUpdate(input: DeliveryPromiseUpdateInput!): DeliveryPromiseUpdatePayload
}
type DeliveryPromiseUpdatePayload {
  deliveryPromise: DeliveryPromise
  userErrors: [UserError!]!
}
```

Later, the team wants calendar dates instead of timestamps. Rather than changing `earliestDeliveryAt`, they add `earliestDeliveryDate: Date`, mark the old field `@deprecated(reason: "Use earliestDeliveryDate")` in the next version, contact the apps that use it most, and remove it only after the old field's last supported version expires.

## Common Misconceptions
- "GraphQL is versionless, so nothing ever breaks." Clients still break when fields are removed, retyped or change meaning; a versioning and deprecation policy is still needed.
- "Non-null everywhere makes the API cleaner." It also makes every field a permanent promise; nullable is the safer default for outputs.
- "Deprecation means we can remove it next release." Clients need the replacement plus at least one full support window, and you should know who still uses it.
- "Mirroring the database schema is fastest." It couples every client to internal storage and makes refactoring a breaking change.
- "DX is the docs team's job." Consistency, error shapes and predictable cost are design decisions made by API owners.

## Socratic Check
1. A team wants to change `Product.price` from tax-inclusive to tax-exclusive, keeping the same field name and type. Is this a breaking change?
<details><summary>Answer</summary>Yes. The schema is unchanged, but every client that displays or calculates with the field now gets different numbers. Add a new, clearly named field (or an argument that selects the behaviour), deprecate the old one with a migration note, and remove it only after the support window.</details>

2. Your platform exposes `shop.locations: [Location!]!`. A merchant with thousands of locations causes timeouts. What do you do without breaking clients?
<details><summary>Answer</summary>Add a paginated connection field (e.g. `shop.locationsConnection(first:, after:)` or a top-level `locations` connection) in a new version, deprecate the unbounded list with a reason pointing to the replacement, possibly cap or cost-limit the old field, track usage and contact heavy users, and remove it after the support window ends.</details>

---

## Quick Summary
- Shape the schema around domain concepts and client tasks, not internal storage.
- Paginate lists, use explicit mutations with payloads and structured userErrors, and treat non-null outputs as permanent promises.
- Know what breaks clients, including semantic changes; ship breaking changes only in new versions.
- Deprecate with a replacement, documentation, usage tracking and a full support window before removal.
- Developer experience comes from consistency, docs, predictable cost and safe retries.

## Next Steps
- Practise: `/learn:practice Platform & API Design`
- Quiz: `/learn:quiz Platform & API Design`
