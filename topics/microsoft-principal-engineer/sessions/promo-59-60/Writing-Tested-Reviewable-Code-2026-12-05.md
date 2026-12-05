# Writing Tested, Reviewable Code — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 59 → 60: Reliable Contributor → Writing Tested, Reviewable Code
> **Level:** intermediate

---

## Positioning
At 59 → 60, your code itself is the main evidence of your reliability: it should arrive tested, in pieces a reviewer can understand quickly, and you should handle feedback professionally. Teams trust engineers whose PRs rarely cause regressions and rarely need three rounds of review.

## Core Mechanism

### Unit tests
- **Test behaviour, not implementation.** Assert on outputs and observable effects ("returns 404 when the item is missing"), not on private methods or call order, so refactors do not break tests.
- **Arrange / Act / Assert.** One behaviour per test; name it after the behaviour: `Update_WhenETagStale_Returns409`.
- **Cover the edges.** Null/empty input, boundaries (0, 1, max), error paths, retries/timeouts, and the bug you just fixed (regression test first: write it failing, then fix).
- **Keep them fast and deterministic.** No real network, clock, randomness or shared state. Inject dependencies (interfaces, a fake clock, an in-memory store) so you can control them. Mock only at boundaries you own; over-mocking couples tests to internals.
- **Know the test pyramid.** Many unit tests, fewer integration tests (real database/emulator, real serialization), a small number of end-to-end tests. Each layer catches different bugs.
- **Coverage is a signal, not a goal.** Many Microsoft teams track coverage in the pipeline; a high number with no assertions is worthless. Ask "which bug would this test catch?"

### Small pull requests
- **One logical change per PR.** Separate refactors/renames from behaviour changes; separate mechanical changes (formatting, moving files) so reviewers can skim them.
- **Size.** As a rule of thumb, a few hundred changed lines of real logic is about the limit for careful review. Larger work is split into a stack: interfaces and plumbing, then logic behind a feature flag, then enabling the flag.
- **Feature flags** let incomplete work merge safely and ship dark, which is how most large Microsoft services avoid long-lived branches.
- **The description does half the review.** What and why, linked work item, how it was tested (tests added, manual validation, telemetry query), risk and rollout plan, screenshots for UI. Self-review the diff before requesting reviewers: remove debug code, commented-out blocks and unrelated changes.
- **Make CI green before asking for review.** Do not spend a reviewer's time on a PR that does not build.

### Responding to review
- **Assume good intent and respond to every comment:** fix it, ask a clarifying question, or explain your reasoning with evidence. "Done" plus the commit is fine for small fixes.
- **Separate blocking from non-blocking.** Reviewers often prefix with "nit:" or "optional:". Resolve blockers; take nits when cheap; defer bigger suggestions to a tracked follow-up work item and say so.
- **Move long debates to a call,** then record the decision in the thread so the history is clear.
- **Don't take it personally, and don't just comply.** If you disagree, say why once, with data; if a senior owner still prefers their approach and it is not wrong, accept and move on.
- **Learn the pattern.** If the same comment recurs across PRs (naming, error handling, missing tests), fix it in your habits or a checklist, and consider proposing an analyzer/lint rule.
- **Review others' code too.** Thoughtful reviews on teammates' PRs are part of being a reliable contributor and how you learn the codebase.

## Analogy
A good PR is like a well-packed moving box: one room's contents, clearly labelled, with a list of what is inside and the fragile items marked. Tests are the bubble wrap that let it be moved (refactored) later without breaking.

What it does NOT cover: boxes do not interact once delivered. Code changes do, so integration tests and rollout plans matter beyond the "box" itself.

## Worked Example
You need to add per-tenant rate limiting to an API. Instead of one 1,500-line PR, you send three:

1. **PR 1 – `IRateLimiter` interface + token-bucket implementation + unit tests** (no callers yet).
2. **PR 2 – wire limiter into the request pipeline behind flag `EnableTenantRateLimit` (default off)** with integration tests.
3. **PR 3 – enable the flag in the test ring;** config-only.

Sample unit test from PR 1 using an injected clock:

```csharp
[TestMethod]
public void TryAcquire_WhenBucketEmpty_RefillsAfterInterval()
{
    var clock = new FakeClock(DateTimeOffset.Parse("2026-01-01T00:00:00Z"));
    var limiter = new TokenBucketLimiter(capacity: 2, refillPerSecond: 1, clock);

    Assert.IsTrue(limiter.TryAcquire("tenantA"));
    Assert.IsTrue(limiter.TryAcquire("tenantA"));
    Assert.IsFalse(limiter.TryAcquire("tenantA"));   // empty

    clock.Advance(TimeSpan.FromSeconds(1));
    Assert.IsTrue(limiter.TryAcquire("tenantA"));    // one token refilled
}
```

PR 1 description: *"Adds token-bucket limiter (not yet called). Why: work item #1234, noisy tenants exhausting shared capacity. Testing: 9 unit tests incl. refill and per-tenant isolation; fake clock, no sleeps. Risk: none, no callers. Next: PR 2 wires it behind a flag."*

A reviewer comments: "Why a dictionary instead of `ConcurrentDictionary`?" Good reply: "Good catch: this is called concurrently from request threads; switched to `ConcurrentDictionary` and added a parallel test (commit abc123)."

## Common Misconceptions
- "More mocks mean better unit tests." Heavy mocking tests your wiring, not your behaviour, and breaks on every refactor.
- "100% coverage means it's well tested." Coverage measures executed lines, not checked behaviour.
- "One big PR is more efficient." It is slower to review, gets shallower review, and is harder to revert.
- "Resolving a comment without replying is fine." Reviewers need to see what you did or why you didn't.
- "Tests with `Thread.Sleep` are fine if they usually pass." Time-dependent tests become flaky; inject a clock.

## Socratic Check
1. Your 900-line PR mixes a file rename, a refactor and a bug fix. How would you split it, and in what order?
<details><summary>Answer</summary>Rename/move first (mechanical, quick to approve), then the pure refactor with existing tests proving no behaviour change, then the bug fix with a new regression test. Each PR is small, focused and independently revertible.</details>

2. A reviewer leaves a large design suggestion on a PR that is otherwise ready. What do you do?
<details><summary>Answer</summary>Evaluate it honestly. If it fixes a real problem, change it now. If it's a worthwhile improvement but not blocking, agree, create a follow-up work item, link it in the thread and confirm the reviewer is OK merging. If you disagree, explain why with evidence or take it to a quick call, then record the decision.</details>

---

## Quick Summary
- Unit tests check behaviour, are fast and deterministic, and cover edges and regressions.
- Small, single-purpose PRs with clear descriptions get faster, deeper reviews; use flags to ship incomplete work dark.
- Reply to every review comment; separate blocking from nits; record decisions.
- Reviewing others' code is part of the job.

## Next Steps
- Practise: `/learn:practice Writing Tested, Reviewable Code`
- Quiz: `/learn:quiz Writing Tested, Reviewable Code`
