# Prioritizing for Merchant & Business Impact — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
You are the senior staff developer across three teams in the orders area (roughly 20 developers). Next quarter there is capacity for about 30 developer-weeks of discretionary work after committed items. Peak season starts in 14 weeks, with a change freeze two weeks before. Candidates (all numbers are rough team estimates):

| # | Candidate | What we know | Effort |
|---|-----------|--------------|--------|
| 1 | Fix order-edit lock contention | Caused 2 incidents last peak; each delayed edits for large merchants ~40 min | 8 dev-weeks |
| 2 | Order search for very large catalogues | Support tickets about slow search: ~600/month, mostly from mid-size and large merchants | 12 dev-weeks |
| 3 | CI test-suite speedup for orders component | Suite takes 22 min; ~20 developers run it ~6 times/day; target 10 min | 6 dev-weeks |
| 4 | Custom order-status webhook for one large brand | Requested by sales; tied to a renewal | 5 dev-weeks |
| 5 | Remove legacy order-export code | Ugly, untested, runs nightly without incident | 4 dev-weeks |
| 6 | Product's new "order notes for buyers" feature | Product's top priority; merchant research shows strong demand from small merchants | 10 dev-weeks |

## Your task
- [ ] Size each candidate: reach, effect (with a low/likely/high range), confidence, effort and cost of delay. State your assumptions.
- [ ] Convert at least two engineering items (e.g. 1 and 3) into merchant or business terms. For item 3, compute developer hours saved per week.
- [ ] Produce a ranked recommendation that fits 30 developer-weeks, and state explicitly what is displaced.
- [ ] Write the "no" (or "not now") message for item 4 to the sales lead, including a cheaper alternative and a revisit trigger.
- [ ] Write the paragraph you would post to the product lead where you disagree on one ranking, including what data would change your mind, and how you will commit if overruled.

## Hints
<details><summary>Hint 1</summary>Item 3: (22 − 10) min × 6 runs/day × 20 developers × 5 days ≈ 120 hours/week. Then ask what fraction of that waiting time is actually lost.</details>
<details><summary>Hint 2</summary>Item 1 has a hard cost-of-delay cliff: it is worth much more if it lands before the freeze. Item 5 is low interest debt.</details>

## What good looks like
- Every item is sized with written assumptions and ranges, not single precise numbers.
- Engineering work competes on the same terms as product work.
- Cost of delay drives sequencing (peak-season work before the freeze).
- The recommendation fits capacity and names what slips.
- The "no" is respectful, reasoned, offers an alternative and a trigger.
- Disagreement with product is data-based, curious about their assumptions, and commits once decided.

## When you're done
Run `/learn:practice Prioritizing for Merchant & Business Impact` in Claude Code and paste or point to your answer for feedback.
