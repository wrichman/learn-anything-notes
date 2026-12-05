# Operational Excellence: Telemetry & SLOs — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 61 → 62: Owning a Component → Operational Excellence: Telemetry & SLOs
> **Level:** intermediate

---

## Positioning
At 61 you shipped features; at 62 (Senior SDE) you are expected to *own* a component in production, which means you can say, with data, whether it is healthy and you get paged for the right reasons. Telemetry and SLOs are how that ownership becomes visible to your manager, your on-call rotation and your Connect.

## Core Mechanism

### Metrics, logs, traces: three tools, three questions
- **Metrics** answer "is something wrong, and how much?" They are pre-aggregated numbers (counters, gauges, histograms) with low-cardinality dimensions (region, API, status class). Cheap to store and query, ideal for dashboards and alerts. In Azure this is typically Azure Monitor metrics, or an internal metrics pipeline emitting to Geneva-style systems.
- **Logs** answer "what exactly happened in this case?" They are per-event records with rich context (request ID, tenant, error text). Expensive at scale, so sample success paths, keep failures, and never log secrets or customer content (privacy/EUII rules apply). Queried with KQL in Log Analytics / Application Insights / Kusto.
- **Traces** answer "where did the time go across services?" A trace is a tree of spans sharing a correlation/trace ID (W3C `traceparent`). Use OpenTelemetry so the ID propagates through HTTP, queues and SDK calls. Without propagation you cannot tie your 500 to the downstream dependency that caused it.
- **Rules of thumb:** high-cardinality values (user ID, request ID) go in logs and trace attributes, never as metric dimensions; every log line on a request path carries the correlation ID; instrument at boundaries (incoming request, outgoing dependency call, queue enqueue/dequeue).

### SLIs, SLOs and alerts
- **SLI (indicator):** a ratio of good events to valid events, measured as close to the customer as possible. Examples: `successful requests / total requests` (excluding 4xx caused by the caller), `requests under 300 ms / total requests`. Prefer percentiles or threshold-ratios over averages; averages hide the tail.
- **SLO (objective):** a target for the SLI over a window, e.g. 99.9% of requests succeed over 28 days. Pick it from what customers need and what your dependencies can support, not from what the dashboard happens to show. An internal SLO is usually stricter than any external SLA so you have headroom.
- **Error budget:** `1 − SLO`. At 99.9% over 28 days you may "spend" roughly 40 minutes of total unavailability (or the equivalent fraction of failed requests). The budget turns reliability into a decision rule: budget healthy → ship; budget burning → slow rollouts, prioritize repair items.
- **Alerts:** page on *symptoms* customers feel (SLO burn), not on causes (CPU 80%). Use **burn-rate** alerts: burn rate = observed error rate ÷ budgeted error rate. A common pairing is a fast window (e.g. 14× burn over 1 hour, confirmed over 5 minutes) that pages, and a slow window (e.g. 6× or lower over 6 hours) that opens a lower-severity ticket. Cause-level signals (disk, CPU, queue depth) belong on dashboards and in non-paging tickets.
- **Every paging alert needs:** an owner, a severity mapping (in ICM terms, Sev 2 vs Sev 3/4), a TSG (troubleshooting guide) link, and a dashboard link. An alert that fires and is routinely ignored is a bug; fix or delete it.

### What "owning" looks like at 62
- You can show a dashboard where the top row is SLIs per region/API, then dependencies, then saturation.
- Your alert noise is trending down and every Sev 2 has a TSG.
- After an incident, you add the missing signal rather than just the fix.

## Analogy
SLOs are like a household budget. The SLO is the monthly limit, the error budget is what's left to spend, and the burn-rate alert is the bank telling you "at this rate you will be broke by Tuesday", not "you bought coffee". Metrics are the account balance, logs are the itemised receipts, traces are the record of which shop sent which bill.
**What it does not cover:** money is fungible; reliability is not. Ten minutes of total outage for your biggest tenant can matter more than an hour of slight latency spread thinly, so a single number never replaces judgment about who was hurt.

## Worked Example
Your team owns a document-metadata API behind Azure Front Door, ~20k RPS across 6 regions. The old setup paged on "CPU > 80%" and "any 5xx in 5 min"; on-call got ~30 pages a week, most auto-resolving.

You propose (in a short design doc) one availability SLI and one latency SLI, each at 99.9% over 28 days, and replace the page with a burn-rate alert:

```kusto
// Availability SLI, 5-minute bins, per region (Application Insights requests table)
let slo = 0.999;
requests
| where timestamp > ago(1h)
| where name startswith "GET /metadata" or name startswith "PUT /metadata"
| extend good = toint(success == true or toint(resultCode) between (400 .. 499) and resultCode != "429")
| summarize total = count(), goodCount = sum(good) by bin(timestamp, 5m), region = tostring(customDimensions["Region"])
| extend errorRate = 1.0 - todouble(goodCount) / total
| extend burnRate = errorRate / (1.0 - slo)
| where burnRate > 14   // page-worthy if sustained across the 1h window
```

Note the choice: caller 4xx counts as good (not our fault) but 429 throttling counts as bad (the customer still failed). The CPU alert becomes a Sev 4 ticket. Result after a month: pages drop to a handful a week, each tied to real customer impact, and your Connect can say "cut paging volume ~80% while catching the two real regional incidents within 5 minutes."

## Common Misconceptions
- "More alerts means more reliable." Noisy alerts train people to ignore pages; precision matters as much as recall.
- "Average latency is a fine SLI." Averages hide the tail where real users suffer; use percentiles or threshold ratios.
- "The SLO should be 100%." That leaves zero budget for deploys and dependencies, and you will miss it anyway.
- "Logs can replace metrics." Querying logs for every alert is slow and costly at Azure scale; aggregate to metrics.
- "Putting tenant ID on a metric dimension is free." High cardinality can explode cost or get throttled/dropped by the pipeline.

## Socratic Check
1. Your SLO is 99.9% over 28 days. Halfway through the window you have already spent 90% of the budget, but no incident is open. What do you do, and who do you tell?
<details><summary>Answer</summary>Treat it as a signal, not a non-event: slow or pause risky rollouts, look at the burn breakdown (which region/API/error class), and prioritize repair work over features until the burn stabilises. Tell your manager and the team in standup/ops review with the data; if a dependency is the cause, raise it with that team. The point of an error budget is that it changes priorities before the SLA breaks.</details>

2. Why might "CPU > 80%" be a fine dashboard signal but a bad page?
<details><summary>Answer</summary>It is a cause, not a symptom: high CPU often has no customer impact (autoscale, batch jobs), so it pages without harm and trains people to ignore pages. Conversely customers can be failing at 40% CPU. Page on SLO burn; keep CPU for diagnosis and capacity tickets.</details>

---

## Quick Summary
- Metrics detect, logs explain individual events, traces locate latency across services; correlation IDs tie them together.
- SLI = good/valid events measured near the customer; SLO = target over a window; error budget = 1 − SLO.
- Page on SLO burn rate (symptoms), ticket on causes; every page has an owner, severity, TSG and dashboard.
- Owning a component at 62 means your health story is data-backed and your alerts are trustworthy.

## Next Steps
- Practise: `/learn:practice Operational Excellence: Telemetry & SLOs`
- Quiz: `/learn:quiz Operational Excellence: Telemetry & SLOs`
