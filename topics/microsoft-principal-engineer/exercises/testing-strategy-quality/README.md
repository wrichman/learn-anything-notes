# Testing Strategy & Quality — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~60 min

## Scenario

You own a quota-check feature in an Azure-hosted service: before creating a resource, the service calls `QuotaClient.getUsage(tenantId)` (a dependency owned by another team) and rejects the request if the tenant would exceed its limit. Last month a bug escaped: when the quota service returned `usage: null` for brand-new tenants, one code path failed its numeric validation on `null` and returned "quota exceeded" instead of treating the tenant as having zero usage. Customers onboarding new tenants saw spurious "quota exceeded" errors for two days before a support ticket surfaced it.

The current suite has 40 unit tests (92% line coverage), all with the quota client mocked to return numbers, and 25 E2E tests that take 45 minutes and fail randomly about 10% of the time, so the team usually reruns them until green.

## Your task

- [ ] Open `starter.mjs`. Implement `checkQuota()` correctly and write the missing unit tests marked TODO (edge cases, including the escaped bug). Run `node starter.mjs` until all checks pass.
- [ ] Write the test strategy for this feature as a short table: which behaviours are tested at unit, integration and E2E level, and why each sits at that layer.
- [ ] Propose how to catch this class of bug (dependency returns an unexpected shape) before customers do. Name the test type and what it asserts.
- [ ] Write a plan for the flaky E2E suite: what you'd do this sprint and how you'd keep it from regressing.
- [ ] Propose one safe test-in-production measure for the quota path, with its guardrails.

## Hints
<details><summary>Hint 1</summary>92% coverage didn't help because no test asserted behaviour for a `null` usage. Ask "what values can the dependency actually return?" (null, missing field, negative, string, throttled 429, timeout), not "which lines did I run?".</details>
<details><summary>Hint 2</summary>A contract test against the quota service's schema, or an integration test against a stub that replays real response shapes, catches shape mismatches that hand-written mocks miss. For prod, think of a synthetic probe that creates a resource in a dedicated *new* test tenant on every run.</details>

## What good looks like
- `checkQuota` handles null/missing usage, boundary (exactly at limit), and dependency failure with an explicit, documented choice (fail open vs fail closed) rather than an accident.
- Unit tests assert behaviour, including the regression test for the escaped bug, and are deterministic.
- The layer table pushes each check to the lowest reliable layer and keeps E2E to a few critical journeys.
- The flaky-test plan quarantines with owners and dates, fixes root causes (waits, shared state, test data), and tracks flakiness rate; "rerun until green" is removed.
- The prod measure uses isolated test tenants, bounded blast radius, tagged telemetry and an abort path.

## When you're done
Run `/learn:practice Testing Strategy & Quality` in Claude Code and paste or point to your answer for feedback.
