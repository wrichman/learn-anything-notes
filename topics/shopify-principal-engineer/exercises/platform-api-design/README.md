# Platform & API Design — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
You are the senior staff developer reviewing API changes for a commerce platform's public GraphQL Admin API. The API ships date-based versions quarterly (`YYYY-01`, `YYYY-04`, `YYYY-07`, `YYYY-10`); each version is supported for 12 months after release. Breaking changes may only land in a new version, and anything removed must have been deprecated, with a replacement available, for at least one full support window.

A team submits this change set for the next version:

1. Add `Order.giftMessage: String` (new nullable field).
2. Rename `Customer.acceptsMarketing` to `Customer.emailMarketingConsent`.
3. Add required argument `currency: CurrencyCode!` to the existing `priceRule` query.
4. Change `Product.vendor` from `String!` to `String` (non-null output becoming nullable).
5. Add optional argument `includeArchived: Boolean = false` to `products`.
6. Change `Fulfillment.trackingUrl` to return a URL that now includes a redirect through a link-tracking service.

Usage data shows twelve apps still query `Customer.acceptsMarketing`, three of them heavily.

## Your task
- [ ] Open `starter.py` and implement `is_breaking`, `end_of_support` and `apps_to_contact` so the self-checks pass (`python3 starter.py`).
- [ ] Classify each of the six changes as breaking or non-breaking, with one sentence of reasoning each. Note any that are breaking even though the schema type is unchanged.
- [ ] For change 2, write the deprecation plan: the replacement field, the `@deprecated` reason text, the version where the replacement appears, the earliest version where the old field may be removed, and your outreach plan for the twelve apps.
- [ ] Propose a non-breaking alternative for change 3.
- [ ] Write three API design guidelines you would add to the platform's review checklist based on this change set.

## Hints
<details><summary>Hint 1</summary>For outputs, clients rely on non-null guarantees; weakening one is breaking. For inputs, a new required argument breaks every existing call.</details>
<details><summary>Hint 2</summary>Change 6 has no schema diff at all. Ask whether clients that display, store or compare the URL would behave differently.</details>

## What good looks like
- Every change is classified correctly, including the semantic change.
- The deprecation plan adds the replacement first, gives a clear reason string, respects the support window, and uses usage data for targeted outreach.
- The alternative to a required argument preserves existing calls (an optional argument with a sensible default, or a new field).
- Guidelines are specific and checkable (e.g. "new output fields default to nullable", "semantic changes require a new field").
- The starter's version arithmetic handles year boundaries.

## When you're done
Run `/learn:practice Platform & API Design` in Claude Code and paste or point to your answer for feedback.
