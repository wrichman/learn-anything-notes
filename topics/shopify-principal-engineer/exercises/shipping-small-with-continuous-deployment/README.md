# Shipping Small with Continuous Deployment — Practice

**Difficulty:** 🟢 Beginner · **Mode:** Hands-on code · **Time:** ~40 min

## Scenario
You are adding "estimated delivery date" to the order status page that buyers see after checkout. The work touches a new service object that calls a shipping-rate component, a new GraphQL field, a UI change, and a nullable column to cache the estimate. Your first draft is one 1,400-line PR. The application deploys continuously many times a day, and order status pages receive heavy traffic during sales events. Rollout must be by shop, and you must be able to turn the feature off in seconds.

## Your task
- [ ] Open `starter.mjs` and implement `bucket`, `isEnabled` and `nextStep` so the self-checks pass (`node starter.mjs`).
- [ ] Split the 1,400-line PR into a stack of 3-5 PRs. For each: one-line purpose, whether it changes behaviour, and why it is safe to deploy on its own.
- [ ] Write the rollout plan: stages, minimum time per stage, signals compared against which baseline, and the exact rollback threshold.
- [ ] Describe what happens to data written by the new path if you turn the flag off at 50%.
- [ ] Write the "How to roll back" section of the PR description, naming which lever you would use first and why.

## Hints
<details><summary>Hint 1</summary>For bucketing, hash `flagName + ":" + actorId` with a simple, stable string hash (FNV-1a 32-bit is fine), then take it modulo 100. Including the flag name means different flags do not always pick the same shops.</details>
<details><summary>Hint 2</summary>Monotonic rollout falls out naturally if the bucket never depends on the percentage: enabled means `bucket < percentage`.</details>

## What good looks like
- Bucketing is deterministic, roughly uniform and monotonic as the percentage rises; self-checks pass.
- The PR stack separates the migration, back-end behind a flag, UI behind a flag, and flag removal; each step is independently deployable.
- Rollout plan names stages, dwell time, signals (errors, latency, a buyer-facing signal), the baseline cohort and a numeric threshold.
- Rollback plan prefers flag off, explains when a revert or deploy rollback is needed, and notes that schema changes are not undone by code rollback.
- A flag removal ticket and date are included.

## When you're done
Run `/learn:practice Shipping Small with Continuous Deployment` in Claude Code and paste or point to your answer for feedback.
