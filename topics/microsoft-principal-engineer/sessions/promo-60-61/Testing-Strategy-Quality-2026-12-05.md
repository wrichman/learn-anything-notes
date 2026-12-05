# Testing Strategy & Quality — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 60 → 61: SDE II, Owning Features → Testing Strategy & Quality
> **Level:** intermediate

---

## Positioning

At 59/60 you write tests when asked. At 61 you decide *what* testing a feature needs across layers and own its quality outcome. Microsoft's move to combined engineering (developers own quality, no separate test role on most teams) makes this a core SDE II expectation.

## Core Mechanism

### Unit vs integration vs end-to-end

| Layer | What it checks | Speed / reliability | Typical home |
|---|---|---|---|
| **Unit** | One function/class with collaborators faked; logic, edge cases, error paths | Milliseconds, deterministic | Every PR build |
| **Integration** | Your code with real neighbours: DB/storage emulator, serialization, HTTP client against a real or containerised dependency | Seconds, mostly reliable | PR or CI build |
| **End-to-end (E2E)** | A user scenario across deployed services | Minutes, flakier, costly to debug | Post-deployment in a test environment, plus synthetic probes in prod |

Principles:
- **Push each check to the lowest layer that can catch it.** Parsing edge cases → unit. "Does our query actually work against the real schema?" → integration. "Can a customer create and retrieve an order through the portal?" → E2E.
- **A pyramid, not an ice-cream cone**: many unit tests, fewer integration, a small number of high-value E2E scenarios. Large E2E suites are slow and flaky and teach people to ignore red builds.
- **Mock at boundaries you own**, not everywhere. Over-mocked unit tests pass while the real integration is broken (the classic "mock says 200, real service says 400").
- **Test behaviour, not implementation**, so refactors don't break tests that should still pass.
- **Flaky tests are bugs**: quarantine with an owner and a fix date. A test that fails randomly gets ignored, then hides a real failure.
- **Coverage is a floor indicator, not a goal.** High line coverage with weak assertions proves little; review whether the *risky* paths (error handling, retries, concurrency, back-compat) are tested.

### Test in production, safely

Pre-production environments never fully match production traffic, data shape or scale. Mature Azure-scale teams accept this and add controlled production validation, layered on top of pre-production testing, not instead of it:

- **Safe deployment rings and bake time**: real traffic validates the build in a small blast radius first (see *End-to-End Feature Ownership*).
- **Feature flags / flighting**: expose new code to internal or small cohorts and compare with control.
- **Synthetic transactions (probes/runners)**: scripted E2E scenarios continuously executed against production endpoints using dedicated test accounts/tenants, alerting on failure. They catch breakage before customers report it.
- **Shadow / dark traffic**: duplicate real requests to the new path, discard its responses, and compare outputs and latency. Mind side effects: shadow paths must not write customer data or call external systems twice.
- **Canary analysis**: automatically compare canary vs baseline metrics and halt rollout on regression.
- **Fault injection / chaos experiments**: deliberately inject dependency failures or latency (e.g. with Azure Chaos Studio) in controlled windows to verify resilience and alerts.

Guardrails for any prod testing:
- Test data is clearly marked and isolated (dedicated test tenants), never mixed with customer data, and cleaned up.
- No customer data is accessed or exposed in the process; it follows privacy and compliance rules.
- An instant abort path (flag off, stop the experiment) and a bounded blast radius.
- Metrics tagged so synthetic traffic doesn't distort customer SLIs or billing.

## Analogy

The test layers are like checking a new car. Unit tests are the bench tests on each part (does this brake caliper clamp at the right pressure?). Integration tests put the brake system together on a rig. E2E is a test-track drive. Testing in production is the limited road trial with a safety driver and a kill switch.

What it does not cover: cars are built once and then shipped. Services change many times a day, so the speed and reliability of the test suite is itself a product concern; a slow, flaky suite throttles every future change.

## Worked Example

A retry helper had a bug: it retried non-retryable 400 errors, multiplying load during a customer misconfiguration. The fix plus tests at the right layers:

```ts
// retry.ts
export async function withRetry<T>(op: () => Promise<T>, maxAttempts = 3,
                                   sleep = (ms: number) => new Promise(r => setTimeout(r, ms))): Promise<T> {
  for (let attempt = 1; ; attempt++) {
    try { return await op(); }
    catch (e: any) {
      const retryable = e.status === 429 || e.status >= 500;
      if (!retryable || attempt >= maxAttempts) throw e;
      await sleep(100 * 2 ** (attempt - 1));   // injected so tests don't wait
    }
  }
}

// retry.test.ts (unit: fast, deterministic, behaviour-focused)
test("does not retry a 400", async () => {
  let calls = 0;
  await expect(withRetry(async () => { calls++; throw { status: 400 }; }, 3, async () => {}))
    .rejects.toMatchObject({ status: 400 });
  expect(calls).toBe(1);
});
test("retries 503 then succeeds", async () => {
  let calls = 0;
  const result = await withRetry(async () => { if (++calls < 3) throw { status: 503 }; return "ok"; }, 3, async () => {});
  expect(result).toBe("ok"); expect(calls).toBe(3);
});
```

The rest of the strategy, in the PR description:
- **Integration**: run the real HTTP client against a local stub server that returns 503 then 200, to verify the client surfaces `status` the way `withRetry` expects (the unit test's fake can't prove that).
- **E2E/prod**: no new E2E; the existing synthetic probe for "create order" covers the path. Add a dashboard tile for retry counts by status code, so a regression shows in canary.

## Common Misconceptions

- **"More E2E tests = more confidence."** Past a few critical scenarios, they add slowness and flakiness faster than confidence.
- **"100% coverage means it's tested."** Coverage shows lines ran, not that the behaviour was asserted.
- **"Testing in production means skipping pre-prod testing."** It's an additional layer for what pre-prod can't reproduce.
- **"Mock everything for unit purity."** Mocking dependencies you don't own hides contract mismatches; cover those with integration tests.
- **"A flaky test is just noise; rerun it."** Retry-until-green trains the team to ignore failures and sometimes masks real race conditions.

## Socratic Check

1. A bug escaped where your service sent dates in local time but the downstream service expected UTC. Your unit tests mocked the downstream client. Which layer should have caught it, and what test would you add?
<details><summary>Answer</summary>An integration or contract test. The unit test's mock accepted whatever you sent, so it couldn't detect a contract mismatch. Add a test that serializes a real request with the real client and validates it against the downstream's schema/contract (or a containerised/stub instance enforcing it), including a non-UTC timezone case.</details>

2. Your team wants shadow traffic for a new pricing calculation path. What must you check before turning it on?
<details><summary>Answer</summary>That the shadow path has no side effects: it must not write customer-visible data, charge, send notifications or call external systems in ways that duplicate real actions. Also that its added load fits capacity, that responses are discarded and only compared, that data handling meets privacy rules, that metrics are tagged so it doesn't distort SLIs, and that there's an instant off switch.</details>

---

## Quick Summary
- Unit for logic and edge cases, integration for real boundaries and contracts, a few E2E for critical user journeys.
- Push each check to the lowest reliable layer; keep the pyramid shape.
- Flaky tests are bugs; coverage is a floor, not a goal.
- Test in production safely: rings, flags, synthetic probes, shadow traffic, canary analysis, chaos, each with isolation, bounded blast radius and an abort path.

## Next Steps
- Practise: `/learn:practice Testing Strategy & Quality`
- Quiz: `/learn:quiz Testing Strategy & Quality`
