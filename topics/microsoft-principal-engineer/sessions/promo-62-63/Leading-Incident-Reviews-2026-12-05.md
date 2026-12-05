# Leading Incident Reviews — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 62 → 63: Senior SDE, Leading Projects → Leading Incident Reviews
> **Level:** intermediate

---

## Positioning
Earlier levels participate in on-call and contribute to postmortems; at 63 you are expected to run the review for incidents in your area: drive the timeline, find systemic causes, and make sure repair items actually ship. This is one of the most visible ways a senior engineer improves a whole team's reliability.

## Core Mechanism

### Blameless postmortems
- **Blameless is not "no accountability".** It means assuming people acted reasonably given what they knew, tooling and pressure at the time, and asking *why the system allowed* the action. People remain accountable for completing repair items.
- **Language matters.** Write "the deployment proceeded to Ring 2 while health signals were degraded" not "Alex ignored the alert". Replace "human error" with the conditions that made the error likely: missing guardrail, confusing UI, alert noise, unclear TSG.
- **Psychological safety is the goal.** If engineers fear the review, they hide information, and you lose the data you need.

### Running the review
1. **Before the meeting:** gather an evidence-based timeline from the ICM ticket, deployment logs, telemetry (Kusto queries), chat and bridge notes. Draft it and circulate it 24-48 hours ahead so the meeting is for analysis, not reconstruction.
2. **Timeline with key timestamps:** start of impact, detection (TTD), engagement, mitigation (TTM), and full resolution. Note how it was detected: automated alert, customer report (CRI), or partner team. Customer-detected is itself a finding.
3. **Impact:** customers/tenants affected, regions, duration, SLO/error-budget burn, any customer communications (e.g. service health notices).
4. **Causal analysis:** use "5 whys" or a contributing-factors tree, but avoid stopping at the first cause. Typical branches: trigger (what changed), why it caused impact (latent defect), why detection was slow, why mitigation took long, why blast radius was large.
5. **What went well:** fast rollback, good TSG, a clear incident manager. Reinforce it.
6. **Repair items** (see below), each with owner and date.

Facilitator behaviour: keep it about systems, invite quiet participants, separate facts from hypotheses, park debates that need data, and time-box.

### Repair items that stick
Most postmortems fail not in analysis but in follow-through. Make repairs stick by:
- **Prefer mechanisms over intentions.** Hierarchy: eliminate the hazard (design change) > automate a guardrail (deployment gate, config validation, automatic rollback on health regression) > detect faster (alert, synthetic probe) > document (TSG update) > training/"be more careful". The lower ones decay.
- **Address each phase:** prevent recurrence, detect faster, mitigate faster, reduce blast radius. One item per phase is a good default.
- **SMART and owned:** one owner (a person, not a team), a due date, a definition of done that can be verified ("config validator rejects zero-instance pool; covered by test X; deployed to all rings").
- **Size them honestly.** Split big repairs into a quick mitigation (days) and a durable fix (weeks), both tracked.
- **Track in the backlog with a link to the incident**, and review open repair items in a recurring operations review. Repair items past due should be visible to leadership.
- **Look for patterns across incidents.** Three incidents from the same class (config pushes, certificate expiry, retry storms) justify a bigger investment than any single postmortem would.
- **Verify effectiveness:** after the fix, test it (chaos experiment, game day, replaying the failure in a test ring).

## Analogy
An incident review is like an aviation safety investigation. Investigators don't stop at "pilot error"; they ask why the checklist, the cockpit design and the training made the error possible, and they publish changes to aircraft and procedures, not just reprimands.

What it does NOT cover: aviation reviews are done by independent bodies with long timelines; your review is run by the owning team within days, competing with feature work for the repair budget.

## Worked Example
Incident: a configuration change set a connection-pool max to 0 for one region, causing ~45 minutes of failed requests.

Timeline and analysis excerpt:

```text
Impact: West Europe, 09:12-09:57 UTC, ~18% of requests failed for ~2,100 tenants. Sev2. Availability SLO burned ~60% of monthly budget.

09:05  Config change deployed to West Europe (config-only, not via staged rollout)
09:12  Impact begins (pool exhausted on rollover)
09:31  First CRI from a customer                         <- detection by customer
09:34  Automated alert fires (threshold 20% for 15 min)   <- TTD 22 min
09:41  IcM on-call engaged, joins bridge
09:52  Config reverted
09:57  Error rate back to baseline                       <- TTM 45 min

Contributing factors
  1. Config changes bypassed the ring-based safe deployment used for code.
  2. Schema allowed maxPoolSize=0; no validation.
  3. Alert threshold too coarse to catch 18% errors quickly.
  4. TSG did not mention config as a likely cause; 11 min spent investigating code deploy.
```

Example KQL used to fix the impact window:

```kusto
RequestLogs
| where TIMESTAMP between (datetime(2026-11-20 08:45) .. datetime(2026-11-20 10:15))
| where Region == "westeurope"
| summarize Total = count(), Failed = countif(ResultCode >= 500) by bin(TIMESTAMP, 1m)
| extend FailRate = todouble(Failed) / Total
```

Repair items:

| # | Phase | Item | Owner | Due |
|---|---|---|---|---|
| 1 | Prevent | Route config changes through the same ring rollout with health gates | Lead | +6 wks |
| 2 | Prevent | Schema validation rejects pool size < 1; unit test | SDE II | +1 wk |
| 3 | Detect | Add 5-min fast-burn SLO alert | On-call owner | +2 wks |
| 4 | Mitigate | TSG: "check recent config changes" as step 1; one-click config revert | SDE | +2 wks |

## Common Misconceptions
- "Blameless means nobody is accountable." People own repair items; they are not blamed for the trigger.
- "Root cause is a single thing." Incidents come from several contributing factors; finding one and stopping misses the rest.
- "More action items is better." A few high-leverage, owned mechanisms beat a long list nobody finishes.
- "Update the TSG and remind people to be careful" is a fix. Those decay; prefer guardrails and automation.
- "The review ends when the doc is published." It ends when repair items ship and are verified.

## Socratic Check
1. A draft postmortem's main repair item is "Engineers will double-check config values before deploying." How do you improve it?
<details><summary>Answer</summary>Replace the intention with mechanisms: config schema validation that rejects invalid values, config changes deployed through ring-based rollout with health gates and automatic rollback, and a pre-deployment diff review in the tool. Each gets an owner, a date and a verifiable definition of done.</details>

2. The incident was first detected by a customer report 19 minutes after impact began. Why is that a finding in itself, and what repair would you add?
<details><summary>Answer</summary>Customer-detected incidents mean monitoring failed; time-to-detect directly extends impact. Add a detection repair such as a fast-burn SLO alert or a synthetic probe for the affected path, and check that alert thresholds and windows would have fired within a few minutes for this failure.</details>

---

## Quick Summary
- Blameless reviews ask why the system allowed the failure; people still own repairs.
- Prepare an evidence-based timeline (TTD, TTM, detection source, impact) before the meeting.
- Analyse multiple contributing factors across prevent, detect, mitigate and blast radius.
- Repair items that stick are mechanisms, with one owner, a date, a verifiable done, and visible tracking.
- Look for patterns across incidents and verify fixes work.

## Next Steps
- Practise: `/learn:practice Leading Incident Reviews`
- Quiz: `/learn:quiz Leading Incident Reviews`
