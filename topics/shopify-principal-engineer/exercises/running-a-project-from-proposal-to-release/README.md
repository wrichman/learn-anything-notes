# Running a Project from Proposal to Release — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
You have been asked to lead a project: "Order editing after checkout for buyers". Today, buyers who make a mistake (wrong size, wrong address) must contact the merchant, who edits the order manually in the admin. Support tickets on this are common for apparel merchants. The idea is to let buyers edit their own order for a short window after checkout, within rules the merchant sets.

You will have three developers (including you) and a designer for about ten weeks. The work touches checkout (owned by another team), the orders component, inventory reservation, payments (price differences may need an extra charge or a partial refund), and buyer notification emails. A peak sales period begins in twelve weeks.

## Your task
- [ ] Write a one-page proposal: problem, evidence, who benefits, success metric and guardrails, out of scope, rough size, and the riskiest assumption.
- [ ] Design a time-boxed prototype that tests the riskiest assumption. State the duration, what you will build or measure, and what result would make you change course or stop.
- [ ] Break the build into three or four milestones that each end in something deployable behind a flag. Name owners and the interfaces you must agree with the checkout and payments teams first.
- [ ] Write your "ready to release" checklist, including a decision about the peak period.
- [ ] Write the week-6 update for this situation: the payments team says partial-refund support for edited orders will take three weeks longer than planned.

## Hints
<details><summary>Hint 1</summary>Money is usually the riskiest part: what happens when an edit changes the price, and what happens if the payment step fails after inventory has changed? A prototype can be a sequence diagram plus a spike against a test payment flow.</details>
<details><summary>Hint 2</summary>One option for the week-6 update is a smaller first release: only edits that do not change the price (address, same-price variant swaps). Say what that trades away.</details>

## What good looks like
- Proposal is short, problem-first and has an explicit out-of-scope list and a measurable success metric with guardrails (refund errors, support tickets, checkout conversion).
- Prototype targets the real risk (price changes, inventory and payment consistency) with a clear go/change/stop criterion.
- Milestones are vertical and deployable; cross-team interfaces are agreed first and owners are named.
- Release checklist covers staged rollout by shop, monitoring, runbook, support readiness, rollback, and avoids starting a risky rollout right before the peak.
- Week-6 update leads with the change, gives an honest status, proposes options with trade-offs and makes a clear ask with a deadline.

## When you're done
Run `/learn:practice Running a Project from Proposal to Release` in Claude Code and paste or point to your answer for feedback.
