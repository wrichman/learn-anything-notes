# Cost-Aware Architecture — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
You are the principal engineer for an organization that runs an image-processing API: customers upload images, the service generates thumbnails and stores originals. Last month it handled 300 million requests. Costs: compute $42,000, storage $9,000, data transfer $6,000, logging and metrics $3,000. The compute fleet runs on-demand around the clock, but each instance is busy only about 500 of the 730 hours in a month. Originals are kept in the hot storage tier forever, though 95% of reads hit images less than 30 days old. Leadership asks for a plan to cut unit cost by 40% within two quarters without changing the latency SLO, and has a list of four proposed efficiency projects.

## Your task
- [ ] Open `starter.py` and implement `cost_per_thousand`, `cheaper_option` and `rank_efficiency_projects` so the self-checks pass (`python3 starter.py`).
- [ ] State the unit of value you would track and why, and compute current cost per 1,000 requests.
- [ ] Describe the cost shape of each major component (fixed, linear, superlinear) and which design choices drive it.
- [ ] Decide whether to buy committed capacity for the fleet, show the breakeven, and name the reversibility risk.
- [ ] Propose an efficiency plan ranked by payback, including at least one project you would reject and why, and show the projected unit cost.
- [ ] Describe the mechanism that keeps unit cost from creeping back (tool, adoption, inspection).

## Hints
<details><summary>Hint 1</summary>Breakeven utilization for a commitment is committed rate / on-demand rate. Compare against the hours actually used.</details>
<details><summary>Hint 2</summary>Storage lifecycle tiering for originals older than 30 days and autoscaling (or batching) compute are the usual large, low-risk levers. Check each change against the latency SLO.</details>

## What good looks like
- Unit cost is defined against business value and calculated with all cost categories.
- Commitment decision uses breakeven math plus forecast and reversibility considerations.
- Projects are ranked by payback; long-payback or high-risk work is rejected with a reason.
- Reliability and latency SLOs are explicitly protected.
- A unit-cost dashboard reviewed in an existing forum, plus a cost section in design reviews, keeps savings durable.

## When you're done
Run `/learn:practice Cost-Aware Architecture` in Claude Code and paste or point to your answer for feedback.
