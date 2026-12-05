# End-to-End Feature Ownership — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~60 min

## Scenario

You are the SDE II who owns "Saved Filters" in an Azure-hosted admin portal: users can save a filtered view of their resources and reopen it later. Saved filters are stored in a new table in the team's existing database. The binary with the feature already ships dark in every region; exposure is controlled by the flag `portal.savedFilters.enabled`.

Your lead is on leave for two weeks and has said: "It's yours. Get it to GA safely and tell me how it went." The PM wants GA before a customer event in three weeks. You know three things that the PM doesn't yet: the localisation strings aren't translated, the privacy review for storing filter text (which may contain resource names) hasn't been filed, and there is no TSG.

## Your task

- [ ] Write the rollout plan: stages, audience, bake time and the go/no-go criteria (with numbers) for each promotion.
- [ ] Open `starter.mjs` and implement `isEnabled()` (sticky, deterministic bucketing by tenant, fail safe) and `evaluateGate()` (go/no-go check against your criteria). Run `node starter.mjs` until all checks pass.
- [ ] List the hidden work items (at least five) needed before GA, with which ones block which stage.
- [ ] Write the status message to the PM (copy your lead) explaining the risk to the date and your proposal. Max 150 words.
- [ ] Define what "done" means for this feature, including flag removal.

## Hints
<details><summary>Hint 1</summary>Sticky bucketing: hash `flagName + ":" + tenantId` to a number 0–99 and compare with the rollout percentage. Including the flag name stops the same 1% of tenants being the guinea pigs for every flag. Internal tenants should be on from the dogfood stage regardless of percentage.</details>
<details><summary>Hint 2</summary>Privacy review and localisation are likely to block external exposure but not internal dogfood. Lead with the proposal in the status message ("dogfood next week, external 1% once the privacy review clears; GA date at risk by ~1 week"), not a list of problems.</details>

## What good looks like
- Go/no-go criteria are numeric, written before the data, and include downstream/dependency health, not only the feature's own errors.
- Bucketing is deterministic per tenant, independent per flag, and returns `false` when config is missing or malformed.
- The kill switch is a flag flip, with no redeploy needed; the plan says who can flip it and how fast.
- Hidden work includes privacy/compliance, localisation/accessibility, telemetry/dashboards, a TSG and alerts, and flag removal.
- The status message gives impact on the date, a concrete proposal and what you need from the PM, without blame.
- "Done" includes post-GA metric check and deleting the flag and dead code.

## When you're done
Run `/learn:practice End-to-End Feature Ownership` in Claude Code and paste or point to your answer for feedback.
