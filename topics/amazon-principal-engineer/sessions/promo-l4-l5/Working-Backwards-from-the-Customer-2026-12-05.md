# Working Backwards from the Customer — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L4 → L5: SDE II, Owning Features → Working Backwards from the Customer
> **Level:** beginner

---

## Positioning
At L4 you receive requirements and build them well. At L5 you are expected to understand *why* a feature exists and to push back when the requirements do not serve the customer. That means reading and contributing to a PR/FAQ, translating the customer promise into technical requirements, and defining the customer metrics that will show whether the feature worked. You are not expected to own the product strategy, but you are expected to notice when the engineering plan drifts from the customer problem.

## Core Mechanism

### 1. The PR/FAQ: press release and FAQ
- **Write the launch announcement before the product.** Amazon publicly describes "Working Backwards": a new initiative starts with a mock press release written as if the product has launched, followed by an FAQ. The point is to force clarity about who the customer is and why they would care before investing engineering effort.
- **Typical press-release parts:** a headline and subheading naming the customer and benefit; a summary paragraph; the problem as the customer experiences it; the solution; a quote from a (fictional) customer; how to get started. It is short, roughly a page, and written in plain language with no internal jargon.
- **The FAQ does the hard work.** External FAQs answer what customers will ask (price, availability, how it works). Internal FAQs answer what leaders and engineers will ask: how big is the opportunity, what are the hardest technical problems, what are the dependencies, what are the risks, what will we not do, how will we measure success.
- **It is iterated, not approved once.** PR/FAQs are commonly revised many times; many never turn into products, and that is a useful outcome because a weak idea was killed cheaply.

### 2. The engineer's role
- **Ask the five customer questions.** A commonly cited set: Who is the customer? What is the customer problem or opportunity? What is the most important customer benefit? How do you know what the customer needs or wants? What does the customer experience look like?
- **Turn promises into requirements.** "Your refund appears in seconds" in a press release is a latency and consistency requirement. Find every such sentence and make it measurable, or ask for it to be softened if it cannot be met.
- **Write the technical FAQ entries.** Hard problems, scaling assumptions, dependencies on other teams, security and privacy questions, and "what would make this fail". This is where an L5 adds the most value.
- **Challenge solution-first thinking.** When a request starts from a technology ("let's add ML recommendations"), ask which customer problem it solves and how you would know.

### 3. Customer metrics
- **Measure the customer outcome, not just the output.** Output: "feature launched", "API calls served". Outcome: "share of returns refunded within 1 hour", "orders cancelled because delivery was too late".
- **Pair input and output metrics.** Amazon publicly discusses focusing on controllable input metrics (things the team can directly influence, such as page latency or selection) that drive output metrics (revenue, growth). Engineers mostly own input metrics; say which output metric each one is meant to move.
- **Define the metric precisely.** Numerator, denominator, time window, segment, and how it is collected. "Refund speed" is vague; "p90 minutes from return scan to refund visible in account, per marketplace, weekly" is a metric.
- **Add guardrails.** A metric you push will be gamed or have side effects; pair it with a counter-metric (refund speed with refund-fraud rate; delivery speed with damaged-package rate).

## Analogy
Working backwards is like planning a trip by first writing the postcard you want to send home: "We spent three relaxed days hiking with no long drives." That postcard rules out the itinerary with six cities. The FAQ is the list of questions your travel companions will ask before agreeing to go.

What it does NOT cover: a postcard does not tell you whether the trail is open. A PR/FAQ states the desired outcome; engineering feasibility, cost and risk still have to be worked out, which is why the internal FAQ and design docs exist.

## Worked Example
A team proposes "instant refunds" for returns dropped at a partner location.

Press-release extract and engineer's notes:

```text
HEADLINE  Get your refund the moment you drop off your return
SUMMARY   Customers returning eligible items at a drop-off point now see the refund in
          their account within minutes of the item being scanned.

Engineer's requirement mapping
  "within minutes"        -> p90 scan-to-refund-visible < 5 min; p99 < 30 min
  "eligible items"        -> eligibility rules must be decided at scan time, offline-tolerant
  "the moment you drop"   -> refund event must not depend on the item reaching a warehouse

Internal FAQ (engineering)
  Q: What happens if the drop-off scanner is offline?
  A: Scans queue locally; refunds are issued when they sync. Customer sees "processing".
  Q: How do we limit fraud from refunding before inspection?
  A: Risk score gate; ineligible returns follow the standard path.

Customer metrics
  Input:     p90 scan-to-refund minutes (weekly, per marketplace)
  Output:    repeat purchase rate of customers who returned an item
  Guardrail: refund-abuse rate on instant-refunded returns
```

## Common Misconceptions
- "The PR/FAQ is marketing's job." Engineers are expected to read it critically and own the technical FAQ.
- "Working backwards means asking customers what to build." It means starting from the customer problem and benefit; customers often cannot name the solution.
- "The press release is a commitment." It is a thinking tool; it is iterated and often abandoned.
- "Launch is the success metric." Launch is an output; success is a measured customer outcome.
- "One metric is enough." Without a guardrail, optimising one metric often harms customers elsewhere.

## Socratic Check
1. A PR/FAQ says "search results appear instantly". As the engineer, what do you do with that sentence?
<details><summary>Answer</summary>Turn it into a measurable requirement (e.g. p99 server latency under 100 ms and a client render target), check whether it is achievable with the current architecture, and either commit to it with a plan or ask for the wording to change. A vague promise in the press release becomes a vague acceptance test later.</details>

2. Your team owns checkout latency. Which metric is input, which is output, and what guardrail would you add?
<details><summary>Answer</summary>Checkout page p99 latency is an input metric the team controls. Checkout conversion rate is an output metric it is meant to move. A guardrail could be checkout error rate or order-correctness defects, so latency is not bought by skipping validation.</details>

---

## Quick Summary
- Working backwards starts with a mock press release and FAQ before building.
- The engineer turns customer promises into measurable requirements and writes the hard technical FAQs.
- Ask who the customer is, what the problem is and how you know.
- Measure customer outcomes; own input metrics tied to output metrics.
- Define metrics precisely and pair them with guardrails.

## Next Steps
- Practise: `/learn:practice Working Backwards from the Customer`
- Quiz: `/learn:quiz Working Backwards from the Customer`
