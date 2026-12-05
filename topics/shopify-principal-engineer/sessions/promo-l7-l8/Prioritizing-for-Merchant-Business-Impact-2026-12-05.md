# Prioritizing for Merchant & Business Impact — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L7 → L8: Senior Staff Developer, Multi-Team Impact → Prioritizing for Merchant & Business Impact
> **Level:** intermediate

---

## Positioning
At L7 you help your team choose well among its own projects. At L8 you influence what several teams work on, which means your prioritisation calls move far more engineering time. The bar shifts from "is this technically worthwhile?" to "is this the best use of these teams' next quarter for merchants and the business, compared with everything else they could do, and can I show why?" That requires sizing impact with numbers, saying no to good ideas, and negotiating tradeoffs with product leaders as a peer rather than as a ticket-taker.

## Core Mechanism

### 1. Impact sizing
- **Name the outcome, then the mechanism.** "Reduce checkout failures for large merchants during flash sales" is an outcome; "add a retry layer" is a mechanism. Size outcomes.
- **Use a simple, explicit formula.** Reach (merchants or buyers affected) × size of effect (conversion points, minutes saved, incidents avoided) × confidence, divided by effort. Variants like RICE (reach, impact, confidence, effort) are common; the formula matters less than writing the assumptions down.
- **Translate engineering work into merchant terms.** Reliability: expected incidents avoided × merchant impact per incident (failed checkouts, lost sales, support contacts). Developer productivity: hours saved per week × developers affected, which becomes features shipped sooner. Performance: latency improvements tied to conversion or admin task completion.
- **Ranges beat false precision.** "Between 0.1% and 0.4% of checkout attempts during flash sales" is honest; give low/likely/high and say which assumption dominates.
- **Count the cost of delay.** Some work has a deadline effect: peak-season readiness is worth far more before peak than after; a platform change that unblocks three teams compounds.
- **Size small merchants and large ones separately.** Commerce platforms serve everyone from first-time sellers to very large brands; an improvement can matter enormously to one segment and not at all to another.

### 2. Saying no
- **No to this, yes to that.** Every yes is a no to something else. Frame refusals as a comparison: "This is worth doing; it ranks below X and Y because…"
- **Use "not now" with a trigger.** "We will revisit when more than N merchants request it" or "after the peak-season freeze." This keeps the idea alive without committing capacity.
- **Offer cheaper alternatives.** A config change, documentation, an existing platform capability, or a smaller first slice can address most of the need.
- **Say no in writing, with reasoning.** A short written rationale is reusable when the same request returns and shows the requester they were taken seriously.
- **Protect commitments.** Peak readiness, security and committed migrations should not be silently displaced by the latest urgent request.

### 3. Tradeoffs with product
- **Share one ranked list.** Product and engineering work from the same prioritised list of outcomes; technical work (reliability, migrations, debt) competes on the same impact terms instead of living in a separate, perpetually deferred bucket.
- **Disagree with data, then commit.** Bring the sizing, listen to the product view (strategy, merchant research, commitments), and look for the assumption you disagree on. Once decided, support the decision fully.
- **Make tradeoffs explicit.** "Shipping B2B pricing this quarter means the search migration slips one quarter, and peak latency risk stays at its current level." Leaders can then choose knowingly.
- **Revisit with results.** Measure outcomes after shipping and compare with your estimate; calibrated estimates earn trust for the next negotiation.

### Prioritisation checklist
Outcome named; reach, effect, confidence, effort with ranges; segment breakdown; cost of delay; alternatives considered; what this displaces; decision and rationale written down; success metric and review date.

## Analogy
Prioritising across teams is like managing an investment portfolio with a fixed budget. Each project is an investment with an expected return, a risk and a time horizon; saying no is not rejecting good investments but choosing the best set, and reviewing returns afterwards is how you get better at picking.

What it does NOT cover: money is fungible, people are not. Teams have expertise, morale and context; moving engineers between projects has costs a portfolio model ignores.

## Worked Example
Three teams have capacity for roughly two of these four candidates next quarter. Rough sizing (illustrative numbers):

```text
Candidate                          Reach                Effect (likely)            Conf.  Effort    Notes
A Checkout retry on payment        large merchants in   ~0.2% fewer failed         Med    6 wks     must land before
  gateway timeouts                 flash sales          checkouts at peak                           peak freeze
B Admin bulk-edit speedup          most merchants       ~3 min saved per bulk      High   8 wks     no deadline
                                                        edit; high support volume
C Migrate job queue to shared      3 teams              unblocks 2 roadmap items;  Med    10 wks    compounds
  platform                                              removes 1 on-call rotation
D New report type (sales lead      ~40 large merchants  enables 2 deals            Low    6 wks     cheaper alt: export
  request)                                                                                          + template

Recommendation: A (cost of delay before peak) + C (unblocks two other teams).
B next quarter (no deadline; still high value). D: not now; ship the
export-template alternative (1 wk) and revisit if more merchants ask.
Displaced: B slips one quarter. Product lead disagrees on D; we agreed to
check the 2 deals' needs against the export alternative this week.
```

The written recommendation names what is displaced and offers D's requester a cheaper path instead of a flat refusal.

## Common Misconceptions
- "Engineers should leave prioritisation to product." At L8, engineering judgement about risk, leverage and cost is a necessary input; the goal is a shared decision.
- "Precise numbers make sizing credible." Transparent assumptions and ranges are more credible than false precision.
- "Reliability and debt work cannot be sized." They can, in incidents avoided, merchant impact per incident and hours saved.
- "Saying no damages relationships." Unexplained no's do; a reasoned no with alternatives and a trigger usually builds trust.
- "The loudest request is the most important." Volume and seniority of requesters are signals, not impact.

## Socratic Check
1. A sales leader asks for a feature for one very large merchant, estimated at six weeks. How do you respond?
<details><summary>Answer</summary>Size it like everything else: reach (one merchant, possibly more with similar needs), effect (revenue or retention at stake), confidence and effort, and compare with the current ranked list. Look for a cheaper alternative that meets the core need. If it ranks below current commitments, say "not now" in writing with the reasoning, the alternative and a trigger to revisit; if it ranks above, state explicitly what it displaces.</details>

2. Your team's estimate said a performance project would reduce admin page load by 40%, but it delivered 15%. What should you do with that result?
<details><summary>Answer</summary>Report it openly, explain which assumption was wrong, and use it to calibrate future estimates. Check whether the merchant outcome still moved. Owning misses is what makes future sizing credible to product and leadership.</details>

---

## Quick Summary
- Size outcomes, not mechanisms: reach × effect × confidence ÷ effort, with ranges and written assumptions.
- Express reliability, productivity and debt work in merchant and business terms; account for cost of delay.
- Say no by comparison, with alternatives, a written rationale and a revisit trigger.
- Work from one shared ranked list with product; disagree with data, then commit.
- Measure results against estimates to earn trust.

## Next Steps
- Practise: `/learn:practice Prioritizing for Merchant & Business Impact`
- Quiz: `/learn:quiz Prioritizing for Merchant & Business Impact`
