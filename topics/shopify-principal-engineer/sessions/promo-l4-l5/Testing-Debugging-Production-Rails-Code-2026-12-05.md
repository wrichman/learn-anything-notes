# Testing & Debugging Production Rails Code — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L4 → L5: Software Developer, Shipping Independently → Testing & Debugging Production Rails Code
> **Level:** beginner

---

## Positioning
At L4 your tests pass and someone else usually tells you when production disagrees. At L5 you write tests that are fast and trustworthy enough for a continuous deployment pipeline, you treat a flaky test as a bug rather than an annoyance, and when something goes wrong in production you can go from an alert or a merchant report to the line of code using logs, traces and metrics on your own. In a very large Rails monolith with a shared CI pipeline, slow or flaky tests cost every developer, not just you.

## Core Mechanism

### 1. Fast unit tests
- **Test behaviour at the right level.** Most tests should exercise a model, service object or job directly with Minitest (the Rails default) or RSpec, asserting on outputs and side effects. Fewer tests go through controllers or GraphQL; very few drive a browser.
- **Touch the database only when you need to.** ActiveRecord round trips dominate test time. Use `build` or plain objects for logic that does not need persistence, and create only the records the test needs. Large shared fixtures are fast to load but make tests depend on far-away data; factories are explicit but slow if they cascade. Know which your codebase uses and keep setup minimal.
- **Control time, randomness and the network.** Freeze time (`travel_to`), seed or inject randomness, and stub external HTTP at the boundary so tests never call real services.
- **One behaviour per test, named after it.** `test "refund fails when the order is already fully refunded"` tells the reader what broke without opening the file.
- **Regression test first.** When you fix a bug, write the failing test that reproduces it, then fix the code. It proves the fix and stops the bug from returning.
- **Test selection.** Large monoliths commonly run only tests affected by a change on each push and the full suite on the main branch. That only works if tests declare their dependencies honestly and do not rely on global state.

### 2. Flaky tests
- **Definition.** A flaky test passes and fails on the same code. Any test that fails sometimes on an unchanged commit is flaky, by definition.
- **Common causes.** Order dependence (state leaking between tests: class variables, caches, global config), time (midnight, time zones, DST, `Time.now` vs frozen time), unordered results (asserting array order from a query with no `ORDER BY`), randomness, concurrency and async jobs, real network calls, and timeouts in browser tests.
- **How to find the cause.** Re-run with the same seed to test order dependence; run the test alone and in a loop; compare failure output across runs; check what it shares with the test that ran before it.
- **Policy.** Retrying hides the problem and erodes trust in red builds. A common healthy policy: quarantine (skip with a tracking issue and an owner) quickly so the pipeline stays trustworthy, then fix or delete within a set time. Never mark a test as flaky without an owner.

### 3. Reading logs and traces
- **Structured logs.** Production logs are key/value or JSON records with a request id, shop id, user or job id, duration and status. Search by those fields, not by free text.
- **Correlate with the request id.** One request id ties together the controller log, SQL timings, background jobs it enqueued, and calls to other services. Start from one example request, then widen.
- **Traces show where the time went.** A distributed trace is a tree of spans (controller action, SQL queries, cache calls, HTTP calls). Look for one very long span, or many short identical spans, which is the classic N+1 query pattern.
- **Metrics tell you scope.** Is it every shop or one? Since which deploy? All endpoints or one? A graph of error rate or p99 sliced by deploy, shop and endpoint narrows the search before you read code.
- **Form a hypothesis, then test it.** "This started with deploy X and only affects shops with more than 1,000 variants" leads to a specific diff and a specific test. Write that test before the fix.
- **Never debug by changing production data by hand.** Reproduce locally or in a test with a minimal copy of the shape of the data, not the merchant's private data.

### Debugging checklist
What changed (deploy, flag, data, traffic)? Who is affected (one shop, a segment, everyone)? One example request id and its trace. Hypothesis. Failing test. Fix. Confirm in metrics after deploy.

## Analogy
Fast tests are a smoke alarm in each room: cheap, always on, and specific about where the smoke is. A flaky test is an alarm that goes off when you make toast; after a week nobody gets up when it rings. Logs and traces are the building's CCTV: useless if you scroll through all of it, powerful if you know the time and the door.

What it does NOT cover: smoke alarms do not cause fires, but bad tests can cause harm, by making the suite so slow or noisy that people stop running it.

## Worked Example
Alert: p99 for the admin "Orders" page doubled after this morning's deploys, mostly for large shops.

```text
1. Metrics: p99 up only on OrdersController#index; only shops with >500 orders/day; started at deploy #4812.
2. Pick one slow request from logs:
   request_id=7f3c path=/admin/orders shop_id=1042 status=200 duration_ms=4210 db_ms=3890
3. Trace for 7f3c:
   OrdersController#index                              4210 ms
     SELECT orders ... LIMIT 50                           12 ms
     SELECT fulfillments WHERE order_id = 1001             3 ms
     SELECT fulfillments WHERE order_id = 1002             3 ms
     ... (50 near-identical spans)
     SELECT tags WHERE taggable_id = ? ... (50 more)
4. Diff for #4812: new "tags" column in the orders table view; presenter calls order.tags per row.
5. Hypothesis: N+1 on tags (and an older one on fulfillments).
6. Test: assert the index loads 50 orders with a bounded number of queries.
7. Fix: includes(:tags, :fulfillments) in the query object. Test passes.
8. After deploy: p99 back to baseline; db_ms for the same shop ~120 ms.
```

The developer also files a follow-up to add a query-count guard to the controller test so the next N+1 fails in CI rather than in production.

## Common Misconceptions
- "More tests are always better." Slow, overlapping tests make CI slower for everyone; choose the cheapest level that catches the bug.
- "A retry fixes a flaky test." It hides the failure; the race or leaked state is still there and may be a real production bug.
- "If it passes locally, CI is wrong." CI runs in a different order, with parallelism and different timing; that difference is often the clue.
- "Logs are for when tests miss things; I'll read them if needed." Knowing your feature's normal log and trace shape before an incident is what makes debugging fast.
- "Average latency is fine, so users are fine." Problems hide in the tail and in specific segments (large shops); look at p99 and slice.

## Socratic Check
1. A test passes alone but fails about 1 in 20 times in the full suite. Nothing about the code under test has changed. What do you check first, and why?
<details><summary>Answer</summary>Order dependence and shared state: re-run the suite with the failing seed, then bisect which earlier test leaks state (a cache, a class-level setting, time not restored, a record left behind). Fails-only-in-suite with a stable code under test strongly suggests leakage rather than a logic bug.</details>

2. A trace shows 200 spans of `SELECT variants WHERE product_id = ?`, each 2 ms, inside one request. Why might no single span look alarming, and what would you change?
<details><summary>Answer</summary>Each query is fast, so slow-query logs and per-span thresholds will not flag them; the cost is the count (400 ms plus round-trip overhead). It is an N+1: preload the association (`includes(:variants)`) or batch the lookup, and add a test that bounds the number of queries.</details>

---

## Quick Summary
- Most tests should be fast, isolated, and test behaviour at the model or service level; control time, randomness and the network.
- Write the failing regression test before fixing a bug.
- Flaky tests are bugs: find the cause (order, time, ordering, async, network), quarantine with an owner, and fix quickly.
- Debug from scope (metrics) to one example (request id) to cause (trace), then prove it with a test.
- Look at tails and segments, and watch for many identical short spans (N+1).

## Next Steps
- Practise: `/learn:practice Testing & Debugging Production Rails Code`
- Quiz: `/learn:quiz Testing & Debugging Production Rails Code`
