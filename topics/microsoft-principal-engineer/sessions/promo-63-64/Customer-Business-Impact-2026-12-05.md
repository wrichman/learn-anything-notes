# Customer & Business Impact — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 63 → 64: Leading Across Teams → Customer & Business Impact
> **Level:** intermediate

---

## Positioning
Promotion to Principal is judged on impact, and Microsoft's Connects ask what you delivered and how it mattered to customers and the business. At 64 you are expected to choose work because of its customer outcome and to prove that outcome with data, not just ship technically strong features.

## Core Mechanism

### 1. Connecting work to customer outcomes
- **Start from the customer problem.** Who is affected (which customer segment, internal or external), what they cannot do or what hurts, and how you know: support cases, CSS escalations, customer feedback, telemetry, field asks, lost deals or migration blockers.
- **Build the chain from work to outcome.** Engineering output → system change → customer behaviour or experience → business result. Example: rewrote the provisioning path → p95 create time drops from 90 s to 20 s → fewer timeouts and retries in customer automation → fewer support cases and higher conversion for trial tenants.
- **Distinguish output, outcome and impact.** Output: "shipped the cache". Outcome: "p99 read latency down 60%". Impact: "unblocked two large customers' migrations; support volume for the area down 30%".
- **Know the business model.** For Azure-style services: consumption revenue, cost of goods sold (COGS), availability SLAs and credits, enterprise blockers. For internal platforms: engineering hours saved, incidents avoided, time to ship. A principal can explain how their area makes or saves money.
- **Choose work by impact per effort.** When prioritising, say no to technically interesting work with weak customer outcome, and say it with data.
- **Include reliability and trust.** Preventing outages and security issues is customer impact; quantify it with incidents, minutes of impact or affected customers.

### 2. Measuring impact
- **Define the metric before you build.** Write the success metric, baseline and target in the design doc. Measuring after the fact invites cherry-picking.
- **Pick metrics close to the customer.** Prefer customer-visible success rate, latency at the client, time-to-first-success, or support cases over internal CPU graphs. Add a guardrail metric so you notice regressions elsewhere (cost, error rate).
- **Establish a baseline** over a representative period (weekly seasonality, month-end peaks).
- **Attribute honestly.** Use flags, ring-by-ring rollout or A/B experiments to compare treated vs untreated. When several teams contributed, name your part and credit the rest.
- **Use leading and lagging indicators.** Leading: error rate, latency, adoption. Lagging: revenue, retention, support volume, satisfaction. Report leading indicators early and lagging ones when they arrive.
- **Convert to business units where you can:** COGS saved per month, engineer hours saved, incidents avoided, customers unblocked. Show the assumptions.
- **Write it up.** Connect bullets follow "Did X (scope, how), which resulted in Y (measured), for Z (customer/business)". Include how you influenced others.

## Analogy
Measuring impact is like a doctor judging a treatment: the question is not "did I prescribe the medicine?" but "did the patient get better, compared with what would have happened anyway, and with what side effects?" Baselines, control groups and side-effect checks map directly to baselines, flag-based comparison and guardrail metrics.

What it does not cover: patients are individuals; services have many customer segments, and an improvement for one may hurt another, so segment your metrics.

## Worked Example
Your team reduced timeouts in a regional provisioning API by fixing a lock contention issue, rolled out behind a flag ring by ring.

Measuring the effect, comparing flagged and unflagged regions during rollout:

```kusto
ProvisioningRequests
| where Timestamp between (datetime(2026-10-01) .. datetime(2026-10-29))
| summarize total = count(),
            failures = countif(ResultCode in ("Timeout", "InternalError")),
            p95ms = percentile(DurationMs, 95)
    by FixEnabled, bin(Timestamp, 1d)
| extend successRate = 1.0 - todouble(failures) / total
```

Results: success rate 99.2% → 99.93% where enabled; p95 31 s → 9 s; no change in unflagged regions over the same period, so the gain is attributable. Support cases tagged "provisioning timeout" fell from about 40/month to 6/month over the following two months. Guardrail: compute cost per request flat.

Connect impact statement:

```text
Led diagnosis and fix of lock contention in the provisioning path, rolled out via safe
deployment across all regions with flag-based A/B comparison. Provisioning success rate
rose from 99.2% to 99.93% and p95 latency fell from 31 s to 9 s, cutting related support
cases ~85% (about 40 -> 6/month) and removing a blocker cited by two enterprise customers
in their migration plans. Partnered with the Support and Networking teams, who built the
case tagging and validated the client-side numbers.
```

## Common Misconceptions
- **"Shipping is impact."** Shipping is output; impact is the measured change for customers or the business.
- **"Bigger numbers are always better in a Connect."** Unsupported or unattributable numbers hurt credibility; show the baseline and method.
- **"Internal platform work can't show customer impact."** Internal customers count: engineering hours saved, incidents prevented, faster releases for product teams.
- **"Measure after launch."** Without a pre-defined baseline and metric, you cannot tell signal from noise or seasonality.
- **"Claiming the whole team's result is fine."** Promotion reviewers look for your specific contribution and how you enabled others.

## Socratic Check
1. You cut a service's p99 latency by 50%, but customer success rate and support volume did not change. What does that tell you, and what would you do?
<details><summary>Answer</summary>The latency was probably not what customers were hurting from, or p99 at the server is not what the client experiences. Re-check the customer pain (support cases, client-side telemetry) and report the result honestly as an engineering outcome, maybe with COGS or headroom benefits, rather than claiming customer impact.</details>

2. Why roll out ring by ring with a flag if you also want to measure impact?
<details><summary>Answer</summary>The rollout gives you a natural control group: regions or rings without the change over the same period. Comparing them separates your effect from seasonality, traffic shifts or other teams' changes.</details>

---

## Quick Summary
- Start from a specific customer problem and trace work → outcome → business result.
- Separate output, outcome and impact; Connects reward the last two.
- Define metric, baseline, target and guardrail before building.
- Attribute with flags, rings or experiments; credit others' contributions.
- Translate to business units (COGS, hours, incidents, customers unblocked) and show assumptions.

## Next Steps
- Practise: `/learn:practice Customer & Business Impact`
- Quiz: `/learn:quiz Customer & Business Impact`
