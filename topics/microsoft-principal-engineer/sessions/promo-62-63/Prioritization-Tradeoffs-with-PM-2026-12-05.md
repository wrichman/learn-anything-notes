# Prioritization & Tradeoffs with PM — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 62 → 63: Senior SDE, Leading Projects → Prioritization & Tradeoffs with PM
> **Level:** intermediate

---

## Positioning
At 63 you are expected to be the engineering voice in planning with your PM, not someone who receives a spec. That means framing tradeoffs between scope, quality and time in terms the PM and leadership can decide on, and declining work with evidence rather than reluctance.

## Core Mechanism

### The working relationship
- **PM owns the problem and the "why"; engineering owns the "how" and the cost and risk of each option.** Prioritization is a joint decision; neither side should be surprised by the other.
- **Bring options, not verdicts.** "That's impossible" ends a conversation; "here are three ways, with cost and risk" starts one.
- **Share the same data.** Customer asks, telemetry, incident history, engineering cost estimates and dependency dates should live in one place both of you trust (a planning doc or ADO backlog with fields).

### Scope vs. quality vs. time
- The classic triangle: with fixed people, you can fix at most two of scope, quality and date; the third flexes. In practice, **quality is the dimension that silently flexes** if nobody defends it, and the bill arrives as incidents, on-call load and slower future delivery.
- **Make quality concrete so it can be traded honestly.** Not "we need more time for quality" but specific items: "no automated rollback", "no alert on the new dependency", "load-tested to 1x not 2x peak", "no TSG". Then you can decide which are non-negotiable for GA.
- **Non-negotiables at Microsoft scale** typically include security and privacy (SDL requirements, threat model, compliance), safe deployment (ring rollout, health checks, ability to roll back or flag off), data integrity, and minimum observability (alerts, dashboards, TSG). Accessibility is required for user-facing surfaces. These are not "scope" to trade.
- **Scope is the usual lever.** Cut by slicing: fewer scenarios, one region first, private preview before GA, manual step for v1 behind an internal tool, a single SKU. Preserve the end-to-end path.
- **Time is the most expensive lever** when dates are tied to external events (a conference, a customer commitment, a regulatory deadline). Find out which kind of date it is before negotiating it.
- **Technical debt is a tradeoff, so record it.** If you take a shortcut, file the work item with an owner and a "pay by" milestone, and tell the PM what it costs to leave it.

### Saying no with data
1. **Restate the goal** to show you understand the outcome the PM wants.
2. **Show the cost:** engineer-weeks, what it displaces on the current plan, and risk introduced.
3. **Show the evidence:** usage telemetry (how many tenants hit this path), incident data (Sev2s caused by area X), support volume, latency/error budgets consumed, customer revenue or count behind the ask.
4. **Offer alternatives:** a smaller slice, a later date, a workaround, or swapping out something of lower value.
5. **Make the decision explicit and recorded:** who decided, what was cut, what risk was accepted.

Useful framings: "Yes, if we drop X" (trades within capacity), "Not now, here's when" (sequencing), and "No, because the data says..." (value is low or risk is high). Using an **error budget** is a powerful data-driven no: if the service has burned its SLO budget, reliability work takes priority over new features by prior agreement.

### Prioritization tools (use lightly)
- Impact vs effort, RICE (reach, impact, confidence, effort), or cost of delay. They are conversation aids; the value is in making assumptions visible, not the score.
- Keep a visible "below the line" list so cut items aren't forgotten and stakeholders can see the tradeoff.

## Analogy
Planning with a PM is like packing a carry-on with a travel partner. The bag size (team capacity) is fixed. You can bring more clothes (scope) only by leaving something out, and the passport and medication (security, safe deployment) go in no matter what. Arguing is fine; pretending the bag is bigger is not.

What it does NOT cover: in software the "bag" also shrinks over time if you skip maintenance, because debt and incidents eat capacity.

## Worked Example
The PM asks to add bulk export to the private preview, due in 5 weeks. The team has 3 engineers and the current plan is full.

Message to PM (Teams thread, then summarized in the planning doc):

```text
Goal as I understand it: two preview customers want to move existing data out without scripting our API.

Cost: bulk export is ~4 engineer-weeks (paging over 3 partitions, throttling, a new storage SAS flow,
security review for the new data egress path). Our plan has 0 slack; adding it pushes preview by ~2 weeks
or drops something.

Data:
 - Telemetry: 2 of 11 preview tenants have > 10k items; the rest export fine via List API today.
 - The security review queue is ~3 weeks; a new egress path would need it before preview.

Options:
 A) Keep preview date, ship a documented PowerShell sample using the List API (3 days). Bulk export in GA.
 B) Add bulk export, cut regional failover testing from preview (I don't recommend: that's our main Sev2 risk).
 C) Add bulk export, slip preview to week 7.

Recommendation: A. Happy to join a call with the two customers to confirm the sample unblocks them.
Decision needed by Thursday so we can update the plan.
```

The PM chose A and moved bulk export to the top of the GA backlog; the decision and the "below the line" item were recorded in the planning doc.

## Common Misconceptions
- "Engineers should just push back harder." Pushing back without options and data reads as obstruction; options with costs read as leadership.
- "Quality is a fixed constant." It flexes silently unless you make it explicit and itemized.
- "Saying no hurts my standing." Saying yes to everything and missing dates hurts it more; a well-reasoned no is evidence of 63-level judgement.
- "Prioritization frameworks give the answer." They expose assumptions; the decision is still a judgement.
- "Once cut, it's gone." Keep a below-the-line list with reasons so it can be revisited.

## Socratic Check
1. Your PM says the GA date is fixed. What do you ask before deciding which lever to pull?
<details><summary>Answer</summary>Why it is fixed (external event, customer contract, regulatory, or internal preference), what the minimum lovable scope is for that date, and which quality bars are non-negotiable. If the date is truly fixed, scope is the lever; if it is soft, a short slip may be cheaper than cutting a core scenario.</details>

2. How does an error budget help you say no to a feature?
<details><summary>Answer</summary>If the team has agreed SLOs and a policy that burning the error budget shifts priority to reliability, then exceeding it is an objective, pre-agreed trigger. You point to the budget burn and the incidents behind it rather than arguing opinion, and the feature is sequenced after the reliability work.</details>

---

## Quick Summary
- PM owns the why; you own the how plus its cost and risk; decide jointly.
- Scope, quality and time trade off; make quality concrete and protect non-negotiables (security, safe deployment, observability, data integrity).
- Scope slicing is usually the best lever; understand why a date is fixed before trading it.
- Say no with restated goal, cost, evidence, alternatives and a recorded decision.

## Next Steps
- Practise: `/learn:practice Prioritization & Tradeoffs with PM`
- Quiz: `/learn:quiz Prioritization & Tradeoffs with PM`
