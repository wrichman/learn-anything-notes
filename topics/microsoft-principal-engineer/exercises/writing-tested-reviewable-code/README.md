# Writing Tested, Reviewable Code — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
A teammate wrote a per-tenant token-bucket rate limiter and is about to wire it into your API's request pipeline. It has a single happy-path test. You've been asked to "get it ready to merge": add the tests a careful reviewer would want, fix whatever they reveal, and send it as a reviewable PR. A senior engineer on the team will review it.

Open `starter.mjs` and run `node starter.mjs` (Node 18+, no dependencies).

## Your task
- [ ] **TODO 1:** Implement the five stubbed tests (Arrange / Act / Assert, one behaviour each, using `FakeClock`; no real sleeps).
- [ ] **TODO 2:** Fix the bug(s) your tests expose with the smallest correct change. All tests should print PASS.
- [ ] **TODO 3:** Fill in `NOTES` with the PR description: what/why, testing, risk and rollout (how it will be wired in safely).
- [ ] Propose how you'd split "limiter + tests", "wire into pipeline" and "turn it on" into separate PRs, one line each.
- [ ] The reviewer comments: *"nit: rename `b` to `bucket`. Also, shouldn't this whole thing use a sliding-window log instead of a token bucket?"* Write your reply.

## Hints
<details><summary>Hint 1</summary>Think about the edges of time: what happens to the token count after a tenant is idle for an hour? What happens after half a refill interval?</details>
<details><summary>Hint 2</summary>The reviewer's comment has a non-blocking nit and a design question. Handle them differently: take the cheap nit, and for the design question either explain the trade-off (bursts allowed, memory per tenant) or propose a follow-up work item rather than rewriting the PR.</details>

## What good looks like
- Test names describe behaviour; each test checks one thing and would fail for a specific, plausible bug.
- Tests are deterministic (injected clock) and fast.
- Fixes are minimal: tokens capped at capacity, and a request is granted only with at least one whole token.
- The PR description lets a reviewer understand scope and risk in under a minute, and mentions a feature flag/dark rollout for wiring it in.
- The review reply is courteous, distinguishes nit from design question, and records the outcome (follow-up item or reasoning).

## When you're done
Run `/learn:practice Writing Tested, Reviewable Code` in Claude Code and paste or point to your answer for feedback.
