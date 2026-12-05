# On-Call & Incident Basics — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 60 → 61: SDE II, Owning Features → On-Call & Incident Basics
> **Level:** intermediate

---

## Positioning

Most Microsoft service teams put SDE IIs in the primary on-call rotation for their service. Being able to take an ICM incident, triage it calmly and get customers mitigated without someone senior steering you is one of the clearest signs you are operating at 61.

## Core Mechanism

### The on-call job

As on-call (often called the DRI, directly responsible individual, for the incident) your job is to **restore service**, not to fix the bug. In priority order:

1. **Acknowledge** the page within the team's response time.
2. **Assess** impact and severity.
3. **Mitigate**: stop customer pain.
4. **Communicate**: keep the incident record and stakeholders current.
5. **Hand off** cleanly to root-cause work and the post-incident review.

### Triage: the first 10–15 minutes

Work through these questions quickly and write the answers into the ICM as you go:

- **Is it real?** Check the alert against a second signal (dashboard, synthetic probes, customer reports). Alert noise exists, but assume real until shown otherwise.
- **What is the impact?** Which customers/regions/APIs, what percentage of requests, failing or slow? Numbers beat adjectives.
- **Severity**: map impact to the team's severity definitions. Typically Sev 0/1 = broad customer-facing outage, Sev 2 = significant impact to a subset of customers or a single region, Sev 3/4 = degraded or no immediate customer impact. If unsure, go higher; downgrading later is cheap, under-reacting is not.
- **What changed?** Most incidents correlate with a change: a deployment, a config or flag flip, a certificate expiry, a dependency's rollout, a traffic spike. Check the deployment history and change log for your service *and* key dependencies in the window before onset.
- **Is it us?** If a dependency is failing, engage its on-call via ICM (transfer or link incidents) rather than debugging their service yourself.
- **Do I need help?** Escalate early: page your secondary or the incident manager for Sev 0/1/2, multi-team impact, or when you are 15–30 minutes in without a clear mitigation. Escalating is part of the job, not a failure.

### Mitigation before root cause

Customers care about the outage ending, not about your diagnosis. Reach for the standard mitigations first, ideally from a TSG:

- **Roll back** the suspect deployment, or **turn off the flag** for the new feature.
- **Fail over / drain traffic** from an unhealthy region, cluster or node.
- **Scale out** or restart unhealthy instances (as a stopgap; restarts can destroy evidence).
- **Throttle or shed load**, or disable a non-critical feature to protect the core path.

Rules of thumb:
- If a change correlates with onset and is safe to revert, **revert first, investigate after**. Proving causation first can cost an hour of customer impact.
- **Preserve evidence** before destructive steps when it's cheap: grab a memory dump or logs from one bad instance, note timestamps.
- **One change at a time**, announced in the incident channel, so you know what helped.
- **Verify mitigation** with the same signal that showed the problem; don't declare victory on a hunch.

### Communication

Post a status update at a fixed cadence (e.g. every 30 minutes for high severity): current impact, what's been tried, next step, next update time. For customer-impacting incidents, external communication typically goes through the incident manager / customer-comms process, not directly from you.

### After mitigation

Mitigated ≠ resolved. Open repair items, find root cause, and contribute to the post-incident review (PIR/postmortem): timeline, detection gap, why mitigation took as long as it did, and preventive repair items with owners. Blameless: focus on systems and process, not individuals.

## Analogy

On-call is like an emergency-room doctor. Stabilise the patient first (stop the bleeding, restore breathing), then diagnose. Nobody runs a full genetic panel while the patient is losing blood.

What it does not cover: in software you can often undo the cause instantly (rollback, flag off), which medicine can't. That's why "revert first" is so powerful and why every change should be quickly reversible.

## Worked Example

**02:14** Sev 2 ICM fires: "PUT /orders 5xx rate > 5% in West Europe". You are primary on-call.

First query in the team's Kusto (Azure Data Explorer) logs:

```kusto
RequestLogs
| where TIMESTAMP > ago(2h) and Region == "westeurope" and Operation == "PutOrder"
| summarize Total = count(), Failed = countif(StatusCode >= 500) by bin(TIMESTAMP, 5m), BuildVersion
| extend FailurePct = round(100.0 * Failed / Total, 2)
| order by TIMESTAMP asc
```

Result: failures start 01:58, only on `BuildVersion 4.12.7`, which deployment history shows reached West Europe at 01:55. The previous build `4.12.6` on remaining instances is at 0.1%.

Incident log:

```text
02:14  Ack. Impact: ~18% PUT /orders failing in West Europe, other regions healthy.
02:19  Correlates with build 4.12.7 rollout to WEU at 01:55; 4.12.6 instances healthy.
02:21  Mitigation: halt rollout of 4.12.7; initiate rollback of WEU to 4.12.6.
       Captured logs + 1 process dump from a failing instance first.
02:22  Status posted; next update 02:50. Paged secondary as FYI.
02:41  WEU fully on 4.12.6. PUT /orders 5xx back to 0.1% (same query). MITIGATED.
02:45  Repair item: root-cause 4.12.7 failure; block re-deploy until fixed. PIR scheduled.
```

Time to mitigation: 27 minutes, without knowing the root cause yet. The cause (a null config value in the new build's serializer) was found the next morning from the saved dump.

## Common Misconceptions

- **"A good on-call engineer finds the root cause during the incident."** A good on-call engineer shortens customer impact. Root cause usually comes afterwards.
- **"Escalating means I couldn't handle it."** Late escalation is the failure; early escalation is expected behaviour.
- **"Restarting fixed it, so we're done."** That hides the cause and it will recur. Mitigated isn't resolved.
- **"I should prove the deployment caused it before rolling back."** If rollback is safe, correlation is enough to act.
- **"Severity is a judgement of how hard the bug is."** Severity measures customer impact, not technical difficulty.

## Socratic Check

1. Errors spike right after your team's deployment *and* a dependency's config change in the same 10-minute window. What do you do first?
<details><summary>Answer</summary>Roll back your own deployment if it is safe and fast, since that's the lever you control, while engaging the dependency's on-call through ICM in parallel to check their change. Use scoping data to prioritise: if failures are only on your new build version, your change is the likely cause; if they appear on old and new builds alike, suspect the dependency. Don't wait for certainty before acting on a safe mitigation.</details>

2. Why capture a dump or logs before restarting an unhealthy instance, given that mitigation comes first?
<details><summary>Answer</summary>A restart destroys in-memory state that may be the only evidence of the root cause. If capturing takes a minute or two, it's worth doing because it prevents recurrence. If impact is severe and capture would take long, mitigate first and rely on whatever telemetry already exists. It's a cost trade-off, not a rule to block mitigation.</details>

---

## Quick Summary
- On-call's priority: acknowledge → assess → mitigate → communicate → hand off.
- Triage: is it real, what's the impact, what severity, what changed, is it us, do I need help.
- Mitigate before root cause: rollback, flag off, failover, scale, shed load, ideally from a TSG.
- One change at a time; verify mitigation with the same signal that alerted.
- Mitigated ≠ resolved: repair items and a blameless PIR follow.

## Next Steps
- Practise: `/learn:practice On-Call & Incident Basics`
- Quiz: `/learn:quiz On-Call & Incident Basics`
