# Correction of Errors & Operational Reviews — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
You are a senior engineer asked to write the COE for last Tuesday's event in your team's "payments authorisation" service, and to prepare the weekly ops review. Facts from the ticket and graphs:

- 14:05 a database client library upgrade was deployed to all hosts in one Region in a single wave (the pipeline's staged rollout was disabled two months ago to "speed up deploys" and never re-enabled).
- The new library defaulted to a connection pool of 10 instead of 100. Under peak traffic, requests queued for connections.
- 14:06 p99 latency rose from 120 ms to 2.8 s; 9% of authorisations timed out. Customers saw "payment failed, try again"; many retried, adding load.
- 14:31 the latency alarm fired (it requires p99 > 2 s for 20 minutes). 14:44 the on-call identified the deploy. 14:52 rollback complete. 14:58 recovered.
- The on-call runbook did not mention rollback as a first step.
- Ops data for the last four weeks is in `starter.py`.

## Your task
- [ ] Open `starter.py` and implement `availability`, `mean_minutes`, `overdue_items` and `week_over_week_change` so the self-checks pass (`python3 starter.py`).
- [ ] Write the COE impact statement with numbers and the timeline, including time to detect and time to mitigate.
- [ ] Write the five whys, branching for at least two contributing causes (the trigger and the slow detection).
- [ ] Write four action items using the strength order (eliminate > automate > detect > document), each with an owner role, a due date and how you will verify it works.
- [ ] Add one action item that generalises beyond this service.
- [ ] Using the metrics from the starter, write three bullet points for the weekly ops review: one trend to discuss, one overdue COE item, one question you expect.

## Hints
<details><summary>Hint 1</summary>Why was the staged rollout disabled and why did nothing notice it was off? That branch of the whys is more important than the library default.</details>
<details><summary>Hint 2</summary>The alarm took 25 minutes to fire because of its 20-minute window. What alarm would have detected a 9% timeout rate within 3 minutes without paging on noise?</details>

## What good looks like
- All self-checks pass, and the ops-review bullets use the computed numbers.
- Impact is quantified (percentage, duration, customer-visible effect); detection and mitigation times are explicit.
- Five whys reach mechanisms (pipeline safety disabled without a guard, alarm design, library default not tested under load), not "the engineer should have checked".
- Action items are mechanisms with owners, dates and verification (e.g. game day, canary test); none rely only on carefulness.
- A generalisation item covers other pipelines or services with disabled safety checks.
- The ops-review points focus on trends and anomalies, not a recital of green metrics.

## When you're done
Run `/learn:practice Correction of Errors & Operational Reviews` in Claude Code and paste or point to your answer for feedback.
