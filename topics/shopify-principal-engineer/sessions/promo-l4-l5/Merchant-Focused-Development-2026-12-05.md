# Merchant-Focused Development — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L4 → L5: Software Developer, Shipping Independently → Merchant-Focused Development
> **Level:** beginner

---

## Positioning
At L4 you build what the ticket says. At L5 you understand *why* the ticket exists: which merchants it helps, what problem they have today, and how you will know it worked. Shopify publicly puts merchants (the businesses that sell using the platform) at the centre of how it describes its mission and priorities. For a developer that means making small product decisions well on your own, such as defaults, error messages, edge cases and performance, because you know who is on the other side of the screen, and showing impact in merchant terms rather than in lines of code.

## Core Mechanism

### 1. Who the merchant is
- **Merchants are not one persona.** They range from a solo founder selling from a kitchen table, to a growing brand with a small team, to very large businesses with staff accounts, custom apps and international storefronts. A change that is a convenience for one can be a breaking change for another.
- **Merchants have their own customers.** Buyers interact with storefronts and checkout; merchants and their staff use the admin and mobile app; partners and developers build apps and themes against the APIs. Ask which of these your change touches, and who gets the support ticket if it goes wrong.
- **Merchants are busy and their money is at stake.** Most are not technical. They notice when checkout is slow, when an order export breaks their accounting, or when a setting changes under them during a sale. Reliability and predictability are product features.
- **Build empathy from real signals.** Support tickets and community forum threads, merchant interviews run by research teams, session recordings or usability tests where available, and using the product yourself as a merchant on a test shop. Reading the support queue for your area for an hour teaches more than a week of guessing.
- **Respect the ecosystem.** Apps and themes depend on API behaviour and data shapes. Changes to public APIs follow a versioning policy (the GraphQL Admin API is versioned and older versions are deprecated on a published schedule), so "small" changes to a field can break partners.

### 2. Making merchant-centred decisions as a developer
- **Restate the problem in the merchant's words** before you design: "When I get 500 orders overnight, I can't tell which need manual review" is more useful than "add a filter".
- **Pick safe defaults.** New behaviour should usually be opt-in or invisible for existing merchants until it is proven, especially anything that changes money, taxes, inventory or what buyers see.
- **Design for the edges.** Very large catalogues, many locations, multiple currencies and languages, right-to-left text, slow mobile connections, staff with limited permissions. Large merchants find your O(n²) loop first.
- **Write errors for humans.** Say what happened, why, and what the merchant can do next. "Something went wrong" generates support tickets.
- **Performance is a merchant feature.** Slow admin pages cost merchants time; slow storefronts and checkouts cost them sales.

### 3. Measuring merchant impact
- **Define success before you build.** One primary metric tied to the merchant problem (for example "share of merchants who complete setup of local delivery within a day"), plus guardrails that must not get worse (checkout conversion, error rate, support contact rate, latency).
- **Prefer outcome metrics over output.** "Shipped the filter" is output. "Merchants with more than 100 daily orders now review flagged orders 40% faster" is outcome.
- **Use cohorts and comparisons.** Compare flag-on vs flag-off shops, or before vs after with seasonality in mind. Black Friday/Cyber Monday and other peaks distort everything; avoid reading results across them.
- **Combine numbers and stories.** Adoption and retention data tell you *how many*; support tickets and interviews tell you *why*. Both belong in an impact summary.
- **Close the loop.** After launch, check the metric, read new tickets about the feature, and write a short note on what you learned. That note is also evidence for your own growth.

### Merchant-impact checklist
Which merchants and which surface; problem in their words; default behaviour for existing merchants; edge cases at large scale; error messages; primary metric and guardrails; how you will hear about problems after launch.

## Analogy
Building for merchants is like being the kitchen in a restaurant where the waiters are the merchants and the diners are their buyers. You rarely meet the diners, but every slow plate or wrong order lands on the waiter. A good cook asks the waiters what goes wrong, not just what is on the order slip.

What it does NOT cover: in a restaurant, the kitchen controls the menu. In a platform, merchants customise and extend it with apps and themes you do not control, so compatibility matters as much as the dish.

## Worked Example
Ticket: "Add a bulk 'mark as fulfilled' action to the orders list." Before coding, the developer reads 30 related support tickets and writes:

```text
Problem (merchant words): "After a pop-up market I hand out 200 orders in person and have to
fulfil them one by one; it takes an hour and I sometimes miss one."

Who: small and mid-sized merchants doing in-person pickup or events. Also used by staff accounts
with limited permissions (must respect "fulfil orders" permission).

Decisions
  Default: action only visible to staff with fulfil permission; no change for others.
  Edges: 250-order selection cap per action, processed in a background job with progress;
         partial failures listed by order number with the reason; no emails to buyers unless
         the merchant ticks "notify customers" (default off, matches existing single-order flow).
Success
  Primary: median time to fulfil >= 50 orders in one session (baseline from event logs).
  Guardrails: fulfilment error rate, support tickets tagged "fulfilment", orders list p95.
  Read-out: 4 weeks after 100% rollout, compare flag-on vs flag-off cohorts.
```

Four weeks later the summary reports adoption, the time saved, one guardrail regression (a spike of tickets about buyers not being notified) and the follow-up: make the notify choice more visible.

## Common Misconceptions
- "Product managers own the merchant; developers own the code." Developers make dozens of merchant-facing decisions per feature; knowing the merchant makes them better.
- "Our biggest merchants represent everyone." Large and small merchants have different needs; design for the range and test the extremes.
- "Usage proves value." High usage of a confusing feature can mean merchants are forced to work around something; pair numbers with qualitative signals.
- "A small change to an API field is internal." Partners and apps depend on public API behaviour; follow the versioning policy.
- "Impact is the launch." Impact is the measured change in merchant outcomes after launch.

## Socratic Check
1. You change the default sort of the orders list from "newest" to "needs attention" because it tested well with new merchants. What could go wrong for existing merchants, and how would you ship it?
<details><summary>Answer</summary>Existing merchants and their staff have habits, saved workflows and possibly apps or scripts that expect the old order; a silent change can make them miss orders. Ship it as opt-in or only for new shops first, communicate the change, measure guardrails (missed or late fulfilments, support tickets) and roll out gradually.</details>

2. After launch, your feature's weekly active usage is high, but support tickets about it are also rising. How do you decide whether it is working?
<details><summary>Answer</summary>Go back to the primary outcome metric (did the merchant problem get better?) and read the tickets to see why they are coming in. High usage plus tickets can mean the feature is needed but confusing or buggy. Compare against the baseline and flag-off cohort, fix the top ticket reason, and report both the number and the story.</details>

---

## Quick Summary
- Merchants range from solo founders to very large businesses; know which ones and which surface (admin, storefront, checkout, API) your change touches.
- Build empathy from support tickets, research and using the product as a merchant.
- Choose safe defaults, design for large-scale edges, and write errors merchants can act on.
- Define a primary outcome metric and guardrails before building; compare cohorts and avoid reading across peak seasons.
- Report impact in merchant terms with both numbers and stories.

## Next Steps
- Practise: `/learn:practice Merchant-Focused Development`
- Quiz: `/learn:quiz Merchant-Focused Development`
