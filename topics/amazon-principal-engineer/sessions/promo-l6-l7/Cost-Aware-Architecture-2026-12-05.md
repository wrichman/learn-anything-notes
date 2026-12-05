# Cost-Aware Architecture — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L6 → L7: Principal SDE, Org-Wide Direction → Cost-Aware Architecture
> **Level:** advanced

---

## Positioning
At L6 cost is usually a constraint someone else hands you: "stay within this budget" or "reduce the bill by 10%". At L7 cost is a first-class design property, like latency and availability, that you set targets for, measure per unit of business value, and trade off explicitly across an organization. Amazon's "Frugality" Leadership Principle frames this publicly as accomplishing more with less, and AWS public guidance (the Well-Architected Framework's cost optimization pillar and AWS writing on frugal architecture) treats cost as a non-functional requirement. The principal's job is to make cost visible per transaction, design so cost scales with value, and run efficiency work as a portfolio rather than a panic.

## Core Mechanism

### 1. Frugality as a design input
- **State a cost target in the design doc**, next to latency and availability: "cost per 1,000 orders under $X at peak", not "keep costs low".
- **Align cost with revenue or value.** A system whose cost grows with traffic is fine if value grows too. Danger is cost that grows faster than value (fan-out per request, per-tenant fixed infrastructure for tiny tenants, logs that grow with request size squared).
- **Every architecture choice has a cost shape.** Synchronous fan-out multiplies calls; caching trades memory for compute and downstream load; multi-region active-active roughly doubles fixed infrastructure; cell-based isolation improves blast radius but adds per-cell overhead. Name the shape and choose deliberately.
- **Observability costs too.** Logs, metrics with high-cardinality dimensions, and traces can rival compute. Sample, set retention and log levels by value.
- **Frugality is not cheapness.** Cutting redundancy that protects customers is false economy. The goal is no waste, not minimum spend.

### 2. Cost per transaction
- **Pick the unit that matches business value**: per order, per 1,000 API requests, per GB ingested, per active customer per month.
- **Allocate all costs to it**: compute, storage, data transfer, managed service charges, logging and monitoring, and a share of shared platforms. Tagging resources by service and team is the precondition.
- **Track it over time and at peak.** Unit cost that falls as volume grows shows economies of scale; unit cost that rises signals a design problem.
- **Use it to compare options.** Two designs with similar latency can differ by 3x in unit cost; the design review should show both numbers.
- **Know the pricing models.** On-demand versus committed or reserved capacity, spot or interruptible capacity for fault-tolerant batch work, storage tiers with lifecycle policies, and data transfer between zones and regions. Commitments are worth it only above a breakeven utilization; they are also partial one-way doors.

### 3. Efficiency programs
- **Build the inventory.** Rank spend by service and cost category; the top few items usually dominate.
- **Prioritize by payback.** Payback months = engineering cost / monthly savings. Prefer short payback and low risk; skip projects whose payback exceeds the system's expected life.
- **Common levers:** right-sizing instances, autoscaling to actual load, deleting idle resources, storage lifecycle and tiering, caching hot reads, batching small requests, compressing payloads, choosing newer more efficient instance families, reducing log volume, and removing cross-zone or cross-region chatter.
- **Make it a mechanism, not a campaign.** Unit-cost dashboards per team, a cost section in design reviews, budget alarms and regular review in an existing operating forum prevent spend from creeping back.
- **Protect reliability.** Every efficiency change still goes through staged deployment and is checked against SLOs; a saving that causes an outage is not a saving.

### Cost review checklist
Unit of value defined; cost per unit at current and peak load; cost shape of each major component; pricing model and breakeven for commitments; observability spend; top-5 cost drivers; efficiency backlog ranked by payback; owner and inspection cadence.

## Analogy
Cost-aware architecture is running a restaurant by cost per plate, not by the total grocery bill. You know which dishes are profitable, which ingredients spoil (idle resources), when buying in bulk (committed capacity) pays off, and you never save money by skipping food safety (reliability).

What it does NOT cover: restaurant costs scale roughly linearly with customers; software costs can be dominated by fixed infrastructure or by nonlinear fan-out, so the cost shape needs explicit analysis.

## Worked Example
An organization runs an order-notification service. A principal builds the unit-cost view and an efficiency plan:

```text
Monthly cost (current)                 Volume: 300M notifications/month
  compute (always-on fleet)  $42,000
  storage (2 years of logs)  $ 9,000
  data transfer (cross-AZ)   $ 6,000
  logging/metrics            $ 3,000
  total                      $60,000   -> $0.20 per 1,000 notifications

Observations
  - Fleet sized for peak 24x7; average utilization 18%
  - Logs kept 2 years; compliance requires 90 days
  - Producers and consumers in different zones by default

Efficiency backlog (engineer-week cost assumed constant)
  Project              Savings/mo  Eng weeks  Payback
  Autoscale fleet        $18,000        6     short
  Log lifecycle (90d)    $ 7,000        1     very short
  Zone-aware routing     $ 3,500        4     medium
  Rewrite in new lang.   $ 8,000       40     longer than system life -> skip
Target: $0.20 -> about $0.11 per 1,000 notifications in 2 quarters,
  with no change to delivery SLO; tracked weekly in the ops review.
```

## Common Misconceptions
- "Cost is finance's job." Engineers make the design choices that determine cost shape.
- "Frugal means cheapest." Removing protective redundancy or observability can cost far more in incidents.
- "Total bill is the metric." Totals rise with healthy growth; unit cost tells you whether efficiency is improving.
- "Committed capacity always saves money." Only above the breakeven utilization, and it reduces flexibility for the commitment term.
- "One big cost-cutting push fixes it." Without unit-cost visibility and review, spend creeps back.

## Socratic Check
1. Your service's total cost rose 40% year over year. Is that a problem?
<details><summary>Answer</summary>Not necessarily. If transaction volume grew 70%, unit cost fell and efficiency improved. If volume grew 10%, unit cost rose about 27%, which points to a design or waste problem. You need cost per unit of value to tell.</details>

2. A capacity commitment costs $0.06 per hour for an instance whose on-demand price is $0.10 per hour. Above what utilization does the commitment pay off, and what else should you consider?
<details><summary>Answer</summary>The breakeven is 0.06 / 0.10 = 60% of hours in the term. Above that, the commitment is cheaper. Also consider forecast confidence over the whole term, planned architecture changes (for example a move to a different instance family or serverless), and that the commitment is hard to reverse.</details>

---

## Quick Summary
- Treat cost as a design property with an explicit target, next to latency and availability.
- Measure cost per unit of business value, with all costs allocated, at current and peak load.
- Understand each component's cost shape and the breakeven for pricing commitments.
- Run efficiency as a portfolio ranked by payback, and keep it alive with mechanisms.
- Frugality removes waste; it never trades away customer-protecting reliability.

## Next Steps
- Practise: `/learn:practice Cost-Aware Architecture`
- Quiz: `/learn:quiz Cost-Aware Architecture`
