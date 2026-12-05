# Operational Ownership & On-Call — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L4 → L5: SDE II, Owning Features → Operational Ownership & On-Call
> **Level:** beginner

---

## Positioning
At L4 you take shifts on the team's on-call rotation and follow runbooks, usually with a more senior engineer close by. At L5 you are expected to *own* the operational health of the features you build: you can be primary on-call alone, you triage and mitigate without waiting to be told how, and the services you ship arrive with the alarms, dashboards and runbooks that make the next on-call's job easy. The shift is from "I answer pages" to "my code is operable, and I improve the rotation".

## Core Mechanism

### 1. You build it, you run it
- **The team that writes the code carries the pager.** Amazon publicly describes a DevOps-style model in which service teams operate what they build rather than handing it to a separate operations group. The incentive is direct: if your feature pages people at 3 a.m., your team feels it and fixes the cause.
- **Operability is part of "done".** A feature is not finished when the code merges; it is finished when it has metrics, alarms with sensible thresholds, a dashboard, a runbook entry, and a safe rollback path. Reviewers at L5 expect you to raise these yourself.
- **Instrument the customer experience, not just the host.** Emit request count, error rate (split 4xx vs 5xx), latency percentiles (p50, p99, p99.9) per API, and dependency call health. CPU and memory alarms are supporting evidence, not the primary signal.
- **Alarms must be actionable.** Each alarm that pages should map to a runbook step. An alarm nobody acts on teaches the rotation to ignore pages; tune it, downgrade it to a ticket, or delete it.

### 2. Tickets and severity levels
- **Severity reflects customer impact and urgency, not how hard the bug is.** Teams commonly use a numbered scale where the highest severities mean broad customer impact and an immediate page (often pulling in more responders), mid severities mean a single service or a subset of customers is affected and the on-call must respond now, and lower severities are worked during business hours.
- **Set severity from evidence.** Ask: how many customers, which functionality, is it getting worse, is there a workaround? Raise severity quickly if the blast radius grows; lowering it later is cheap.
- **The ticket is the incident's log.** Write timestamped updates as you go: what you saw, what you tried, what changed. This keeps others in sync without interrupting you and becomes the raw material for a Correction of Errors (COE) review later.
- **Hand off cleanly.** At shift end, summarise open tickets, ongoing risks and anything "weird but not yet broken" for the next on-call.

### 3. Mitigate first, root-cause later
- **Stop the bleeding before you understand it.** The first goal of an incident is restoring the customer experience. Common mitigations: roll back the latest deployment, shift traffic away from an unhealthy Availability Zone or host, disable a feature flag, scale out, or throttle an abusive client.
- **Prefer reversible, well-practised actions.** Rollback is usually the best first move when a deployment correlates with the start of impact, even if you are "pretty sure" the deploy is not the cause.
- **Escalate early.** If you are not making progress within your team's expected window, page a secondary or the owning team of a dependency. Escalating is ownership, not failure.
- **Preserve evidence.** Before restarting or replacing hosts, capture logs, a thread dump or a heap snapshot if it is cheap, so root-cause analysis is possible later.
- **Root cause comes after recovery.** Once the impact is over, the deep dive and the COE ask "why did this happen and how do we prevent the whole class of problem?"

### On-call readiness checklist for a new feature
Metrics per API (count, errors, latency); alarms tied to runbook entries; dashboard linked from the runbook; rollback tested; feature flag or kill switch; dependency failure behaviour documented; on-call briefed before launch.

## Analogy
Owning your on-call is like a restaurant where the chef who designed the dish also works the line on busy nights. If the dish is hard to plate consistently, the chef suffers and fixes the recipe. Mitigation is the line cook sending out a simpler version of the dish while the kitchen figures out why the sauce keeps breaking.

What it does NOT cover: a restaurant rarely has failures that cascade silently across hundreds of other kitchens. In distributed systems your outage may originate in, or spread to, other teams' services, which is why severity, escalation and dependency ownership matter.

## Worked Example
You are primary on-call for an order-history API. At 02:14 a page fires: 5xx rate on `GetOrderHistory` above 5% for 3 consecutive minutes.

Ticket log:

```text
02:16  Ack'd page. 5xx at 7% and rising, only GetOrderHistory. p99 latency 4.2 s (normal ~300 ms).
02:18  Dashboard: errors started 01:58. Deployment pipeline shows our release finished 01:55 in this region.
       Severity: customer-facing API, one region, subset of requests failing -> team's "page now" level.
02:19  Decision: roll back to previous build (correlation with deploy, rollback tested last week).
02:27  Rollback complete. 5xx back to 0.1%, p99 310 ms. Monitoring 15 min before closing impact.
02:30  Captured logs from 2 affected hosts before they were recycled.
02:45  Impact over. Opened follow-up: new build adds an unbounded query when a customer has >10k orders.
       Pipeline blocked for this change until fixed + load test added. COE draft started.
```

Note what did not happen: nobody debugged the query at 02:19 while customers were failing.

## Common Misconceptions
- "On-call is ops work, separate from engineering." Under you build it, you run it, on-call feedback is what makes the next design better.
- "I should find the root cause before I touch anything." Mitigation comes first; root cause comes when customers are no longer affected.
- "Escalating looks weak." Late escalation is the more common and more costly mistake.
- "More alarms means better coverage." Noisy alarms train people to ignore pages; fewer, actionable alarms are better.
- "Severity is about how complex the bug is." It is about customer impact and urgency.

## Socratic Check
1. A page fires 20 minutes after an unrelated-looking config change shipped by another team, and your latest deploy was two days ago. What do you do first?
<details><summary>Answer</summary>Assess blast radius and set severity, then look for the change that correlates with the start of impact. A recent change anywhere in the request path is the most likely trigger, so engage the owning team (or roll back the config if your team has authority and a tested procedure). Mitigation can be someone else's rollback; your job is to drive it, not to wait.</details>

2. Your feature launches tomorrow. Which three things must exist so that someone else could handle its first page at night?
<details><summary>Answer</summary>Actionable alarms on customer-facing metrics (errors and latency per API), a runbook entry linked from each alarm that names mitigations (rollback, feature flag, traffic shift), and a dashboard showing the feature's health and its dependencies. A tested kill switch or rollback path is a strong fourth.</details>

---

## Quick Summary
- Teams own what they build in production; operability is part of done.
- Alarm on customer-facing signals and make every paging alarm actionable.
- Severity follows customer impact and urgency; raise it early.
- Mitigate first (rollback, traffic shift, flag off), escalate early, preserve evidence.
- The ticket log feeds the COE; root cause comes after recovery.

## Next Steps
- Practise: `/learn:practice Operational Ownership & On-Call`
- Quiz: `/learn:quiz Operational Ownership & On-Call`
