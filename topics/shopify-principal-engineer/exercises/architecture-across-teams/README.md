# Architecture Across Teams — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~50 min

## Scenario
You are a senior staff developer asked to fix how "merchant notifications" (emails, admin alerts, webhooks to apps) work across a large Rails modular monolith. What you find:

- Five teams (Orders, Inventory, Payments, Fulfilment, Marketing) each send notifications their own way. Three built their own retry logic; two call the email provider directly.
- During the last peak season, a slow email provider delayed order-confirmation jobs because they shared a queue with marketing emails.
- A "notifications" component exists but has no owning team. The dependency checker reports 88 violations into its private code and 2 dependency cycles (notifications → orders → notifications).
- The Marketing team wants to extract notifications into a separate service "so we can move faster".
- Leadership wants peak-season reliability improved and is open to funding a small platform team for two quarters.

## Your task
- [ ] Propose the domain boundary: what belongs in the notifications component, what stays in each domain team's component, and which way dependencies point. Explain how you remove the two cycles.
- [ ] Decide whether notifications should become a shared platform, and define its public interface (one or two methods with inputs and guarantees, e.g. idempotency, priority classes).
- [ ] Evaluate the "extract a separate service" proposal against a modular-monolith boundary, with criteria and a "revisit if" condition.
- [ ] Write the migration plan as expand → migrate → contract with named team owners, first consumer, sequencing around peak season, and a progress metric.
- [ ] Explain how you will handle the long tail (the last one or two teams that do not migrate).

## Hints
<details><summary>Hint 1</summary>The peak incident was about isolation: order confirmations and marketing emails need different priority classes and separate queues, whoever owns the code.</details>
<details><summary>Hint 2</summary>Cycles often disappear when the notifications component receives the data it needs (an event or snapshot) instead of calling back into the domain that triggered it.</details>

## What good looks like
- Boundary keeps domain decisions (when and what to notify) in domain teams, and delivery mechanics (queues, retries, providers, preferences) in the platform.
- Dependencies point one way; cycles removed by passing data in.
- Platform has an owner, a narrow interface with explicit guarantees, and priority isolation.
- Extraction is evaluated fairly and rejected or deferred for concrete reasons, with a revisit condition.
- Migration starts with a friendly consumer, avoids risky moves before peak, enforces the boundary at the end, and has a measurable burn-down.
- Long-tail plan is realistic (platform team migrates them, tooling, agreed deadline).

## When you're done
Run `/learn:practice Architecture Across Teams` in Claude Code and paste or point to your answer for feedback.
