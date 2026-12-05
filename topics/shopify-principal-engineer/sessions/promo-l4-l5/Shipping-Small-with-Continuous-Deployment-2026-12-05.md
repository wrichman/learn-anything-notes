# Shipping Small with Continuous Deployment — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L4 → L5: Software Developer, Shipping Independently → Shipping Small with Continuous Deployment
> **Level:** beginner

---

## Positioning
At L4 you get work merged with help deciding how to split and release it. At L5 you ship on your own: you break work into small pull requests, hide unfinished behaviour behind flags, roll out gradually, and know how to undo a bad change in minutes. Shopify has publicly described deploying its main Rails application many times a day through a continuous deployment pipeline with a merge queue (its deploy tool, Shipit, is open source). In that environment, "merged" means "in production soon", so the safety of each change is your responsibility, not the release manager's.

## Core Mechanism

### 1. Small pull requests
- **One reason to change per PR.** Separate refactors, renames and file moves from behaviour changes. A reviewer should be able to say what the PR does in one sentence.
- **Size for careful review.** A rough rule of thumb is a few hundred lines of real logic. Above that, reviewers skim, and skimmed code is where incidents come from.
- **Slice vertically when you can, layer when you must.** A stack might be: (1) add a nullable column, (2) write to it behind a flag, (3) read from it behind the same flag, (4) remove the flag and old path. Each PR is independently safe to deploy.
- **Merged code must be deployable.** Because every merge can reach production within hours, there is no "I'll fix it in the next PR" for broken behaviour that is visible to merchants. Dead code behind an off flag is fine; half-working code on a live path is not.
- **The description is part of the change.** What, why, how it was tested, how it will be rolled out, and how to roll back.

### 2. Feature flags
- **Decouple deploy from release.** Deploying puts code on servers; releasing exposes behaviour to users. Flags let you deploy dark and release later, separately, and reversibly.
- **Kinds of flag.** Release flags (temporary, for rollout), experiment flags (A/B tests), operational flags or kill switches (turn off an expensive feature during an incident), and permission flags (beta access for specific shops). They have different lifetimes; release flags should be removed within weeks.
- **Target by actor, not by request.** Roll out by shop (or another stable actor) using a deterministic hash, so the same merchant sees consistent behaviour and widening from 10% to 50% only adds shops, never flips existing ones off.
- **Test both paths.** While a flag exists, both branches are production code. CI should exercise flag on and flag off.
- **Flag debt is real.** Every flag doubles a code path. Put a removal date or ticket on every release flag, and remove it as the last PR of the stack.

### 3. Safe rollouts and rollbacks
- **Roll out in stages.** For example: internal or staff shops → 1% → 10% → 50% → 100%, pausing at each stage long enough to see real traffic. Hot paths (checkout, payments) deserve slower stages than an admin settings page.
- **Decide your signals before you start.** Error rate, latency (p95/p99), and a business signal such as checkout completion or job failure rate, compared with the flag-off cohort or the previous deploy. Write the rollback threshold down in the PR.
- **Rollback is the default response to doubt.** Turning a flag off or reverting a deploy is fast and cheap; debugging forward in production while merchants are affected is not. Investigate after you are safe.
- **Know your three levers.** Flag off (seconds, no deploy), revert PR and redeploy (minutes, goes through the pipeline), or roll back to a previous deploy (fast, but rolls back everyone else's changes too, so coordinate). Schema changes are the exception: a migration cannot be "un-run" by a code rollback, which is why schema changes are additive and shipped separately.
- **Watch your own deploy.** Stay around after merge until your change is live and the dashboards look normal. "Merge and go to lunch" is how small changes become long incidents.

### Ship-it checklist
PR does one thing; tests cover flag on and off; rollout stages and rollback threshold written down; dashboards or log queries ready; migrations shipped separately and additive; flag removal ticket filed.

## Analogy
Shipping small with flags is like opening a new restaurant menu one table at a time. The kitchen can cook the new dish (deployed) before any waiter offers it (released). You offer it to a few regular tables, watch whether plates come back, and can stop offering it instantly without closing the kitchen.

What it does NOT cover: a restaurant cannot easily "un-serve" a dish, but it also does not have state migrations. In software, data written by the new path may outlive the flag, so rollback must consider data, not just code.

## Worked Example
Feature: let merchants add a gift message to orders. Plan written into the first PR description:

```text
Stack
  PR1  migration: add nullable orders.gift_message (text). No code reads it.
  PR2  model + GraphQL Admin field behind flag :gift_messages (write path), tests flag on/off
  PR3  checkout UI field behind :gift_messages, tests flag on/off
  PR4  remove flag after 100% for 7 days (ticket filed)

Rollout of :gift_messages (by shop id, deterministic)
  staff shops  -> 1% -> 10% -> 50% -> 100%, at least 24h per stage, no stage during a major sale period
  Signals vs flag-off cohort: checkout error rate, checkout p99, order creation failures
  Rollback threshold: error rate > 1.5x control OR p99 +20% for 15 min -> flag off, then investigate

Rollback notes
  Flag off hides the field and stops writes; existing gift_message values stay in the column, harmless.
  Do not revert PR1 while any code reads the column.
```

At 10%, p99 for checkout rises 25% on shops with very large carts. The developer turns the flag off, finds an extra query per line item, fixes it in a new small PR, and resumes at 1%.

## Common Misconceptions
- "Small PRs are slower." They merge faster, get better review, and are cheaper to roll back; total time to production usually drops.
- "A feature flag makes a change safe." It makes release reversible; it does not protect against a bad migration, a crash at boot or a slow query that runs regardless of the flag.
- "Random sampling per request is fine for rollouts." It gives merchants inconsistent experiences and muddles metrics; bucket by a stable actor.
- "Rollback means the change was a failure." Rolling back quickly on doubt is the expected, professional move.
- "Flags can stay forever." Stale flags multiply code paths and test combinations; remove them on schedule.

## Socratic Check
1. You widen a rollout from 10% to 25%, but because of how bucketing is implemented, some shops that had the feature at 10% lose it at 25%. What went wrong and why does it matter?
<details><summary>Answer</summary>The bucketing is not monotonic, for example it re-randomises or uses a different hash per percentage. Correct bucketing hashes a stable actor id (plus flag name) into a fixed bucket 0-99 and enables it when bucket < percentage, so raising the percentage only adds shops. Flipping shops off confuses merchants, can strand data written by the new path, and corrupts the comparison between cohorts.</details>

2. Your PR includes both a migration that renames a column and the code that uses the new name, behind a flag. Why is the flag not enough to make this safe?
<details><summary>Answer</summary>The migration runs on deploy regardless of the flag, and during the deploy old code that still uses the old column name is running. That breaks immediately, and turning the flag off cannot undo the rename. Ship schema changes separately and additively (add new column, dual-write, backfill, switch reads, drop the old one later).</details>

---

## Quick Summary
- In continuous deployment, every merge is close to a production release, so each PR must be small, deployable and reversible.
- Feature flags separate deploy from release; bucket by a stable actor and test both paths.
- Roll out in stages with signals and rollback thresholds written down before you begin.
- Prefer the fastest safe lever (flag off) and investigate after merchants are safe.
- Schema changes are additive and shipped separately because code rollback cannot undo them.

## Next Steps
- Practise: `/learn:practice Shipping Small with Continuous Deployment`
- Quiz: `/learn:quiz Shipping Small with Continuous Deployment`
