# Operational Excellence: Telemetry & SLOs — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~45 min

## Scenario
You just inherited ownership of a notification-delivery service (an Azure-hosted API plus a queue worker, 5 regions). On-call gets ~25 pages a week. The current alerts are: "CPU > 80% for 5 min", "any HTTP 5xx in 5 min", and "queue length > 10,000". Customers (other internal teams) complain that sends are sometimes delayed by minutes, but nobody can say how often. Your manager asks you to "make this component's health measurable and the pager sane" before the next ops review.

## Your task
- [ ] Define two SLIs (one availability, one latency/freshness) as precise good/valid ratios, stating which events are excluded and why.
- [ ] Pick an SLO and window for each, and compute the error budget in minutes and in failed requests at 1M requests/day.
- [ ] Open `starter.py` and implement `sli`, `error_budget_remaining` and `burn_rate`, then `should_page` for a two-window burn-rate policy. Run `python3 starter.py` until all checks pass.
- [ ] Rewrite the three existing alerts: for each, say keep-as-page, demote-to-ticket, move-to-dashboard, or delete, with a one-line reason.
- [ ] List the telemetry you would add (metric, log field, or trace span) so the "delayed by minutes" complaint becomes measurable end to end.

## Hints
<details><summary>Hint 1</summary>For a queue-based system, "freshness" (time from enqueue to delivered) is often the SLI customers actually feel. That needs the enqueue timestamp carried in the message and a correlation ID propagated across the queue hop.</details>
<details><summary>Hint 2</summary>Burn rate = observed error rate ÷ (1 − SLO). A page should require both a long window (to avoid blips) and a short window (so it resets quickly once fixed) to exceed the threshold.</details>

## What good looks like
- SLIs are ratios of events, measured close to the customer, with explicit exclusions (e.g. caller 4xx).
- SLO targets are justified by customer need and dependency limits, not "whatever we hit last month".
- Error-budget arithmetic is correct and translated into something a manager can act on.
- Paging is symptom-based (burn rate); cause-based signals become tickets or dashboards.
- Telemetry plan covers metrics, logs and traces with correlation across the queue, with no customer content or secrets logged.
- `starter.py` passes all self-checks.

## When you're done
Run `/learn:practice Operational Excellence: Telemetry & SLOs` in Claude Code and paste or point to your answer for feedback.
