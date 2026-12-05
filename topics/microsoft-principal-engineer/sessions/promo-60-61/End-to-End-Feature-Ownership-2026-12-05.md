# End-to-End Feature Ownership — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 60 → 61: SDE II, Owning Features → End-to-End Feature Ownership
> **Level:** intermediate

---

## Positioning

At 59/60 you are judged on whether the tasks you were given landed well. The jump to 61 (SDE II) is typically about being the person a lead can hand a whole feature to, ambiguous edges included, and trust that it reaches customers safely without them tracking every step.

## Core Mechanism

### What "owning" means at this level

Ownership is not "I wrote most of the code". It is being accountable for the outcome across the full lifecycle, and visibly so:

1. **Spec / requirements**: you clarify the problem with the PM, write down acceptance criteria and non-goals, and surface open questions early instead of guessing.
2. **Design**: a short feature design doc (see *Design Docs for Features*) for anything that touches APIs, storage, or other teams.
3. **Breakdown and plan**: work items in Azure DevOps (or the team's tracker) sized to days, with dependencies on other teams called out and owners named.
4. **Build**: code, tests, telemetry and the feature flag go in *together*; telemetry is not a follow-up item.
5. **Rollout**: staged exposure behind a flag, with explicit go/no-go criteria at each stage.
6. **Operate**: dashboards, alerts and a TSG (troubleshooting guide) exist before you take real traffic; you are the first person paged-in for your feature's incidents during rollout.
7. **Close out**: the flag is removed, dead code deleted, docs updated, and you can state the impact with a number.

The test of ownership: if the feature breaks at 2 a.m. three weeks after launch, does the on-call engineer find a TSG, a dashboard and a kill switch, or do they have to page you?

### Rollout in a Microsoft-style safe deployment model

Azure-scale services typically follow Safe Deployment Practices (SDP): a binary goes through rings (for example an internal/canary region, then a small production region, then progressively larger batches of regions) with bake time between stages and health signals gating promotion. Two independent dials exist:

- **Code deployment**: the binary reaches machines. Governed by the service's release pipeline (EV2-style orchestration or equivalent).
- **Feature exposure**: whether the new code path actually runs. Governed by feature flags / flighting.

Decoupling these is the point. You ship the binary "dark", then turn the feature on gradually and independently of the deployment train.

### Feature flags done properly

- **Default off and fail safe**: if the flag service is unreachable, the code takes the old path.
- **Targeting order**: internal tenants/dogfood first, then a small percentage of external traffic, then broader percentages, then GA. Typical shapes: 1% → 5% → 25% → 50% → 100%, with bake time sized to how quickly bad signals would show up.
- **Sticky bucketing**: hash a stable key (tenant ID, user ID) so a given customer does not flip between old and new on every request.
- **Go/no-go criteria written in advance**: e.g. "error rate on the new path within 0.1 percentage points of control; p99 latency regression under 10%; zero Sev2+ ICMs attributed". Deciding thresholds after looking at the data is how regressions get rationalised.
- **Kill switch**: turning the flag off must be faster than a rollback and must not require a deployment.
- **Flag debt**: every flag gets an owner and a removal date. Stale flags multiply test permutations and are a known source of incidents when someone flips an old one.

### Behaviours that read as "61"

- You find the hidden work (migration, backfill, compliance/privacy review, localisation, accessibility, docs) before it becomes a late surprise.
- You communicate status without being asked, especially bad news, with a proposal attached.
- You make small scope decisions yourself and escalate only the ones that change dates or customer promises.
- After launch you check the metric that justified the feature, not just that it didn't page.

## Analogy

Owning a feature is like being the general contractor on a house extension rather than the bricklayer. You don't lay every brick, but you get the permits, sequence the trades, make sure the electrics are inspected before the walls close, and hand the owner the keys and the fuse-box map. The feature flag is the circuit breaker you can flip without tearing the walls down.

What it does not cover: a house is finished at handover; software is operated for years. The "fuse-box map" (TSG, alerts, dashboards) matters more in software because someone else will be on call for it at 2 a.m.

## Worked Example

**Feature:** add "export to CSV" for large audit logs in an Azure-hosted admin portal. Exports run asynchronously against a storage account.

Rollout plan, as it appears in the feature's design doc:

```yaml
feature: AuditLogCsvExport
flag: audit.export.csv.enabled        # default: false, fail-closed
bucketing_key: tenantId               # sticky per tenant
owner: feature DRI (SDE II)
removal_target: 2 sprints after 100%

stages:
  - name: dogfood
    audience: internal Microsoft tenants
    bake: 3 days
  - name: canary
    audience: 1% external tenants, single region
    bake: 2 days
  - name: broad
    audience: 10% -> 50% external, all regions
    bake: 2 days per step
  - name: ga
    audience: 100%

go_no_go:   # checked from the feature dashboard before each promotion
  export_job_failure_rate: "< 0.5%"
  export_p95_duration: "< 5 min for <= 1M rows"
  portal_api_p99_regression: "< 10% vs control tenants"
  icm_sev2_plus_attributed: 0

kill_switch: set flag to false; no redeploy; in-flight jobs finish
tsg: link to TSG "AuditLogCsvExport - failed or slow exports"
```

During canary, the dashboard shows export failures at 2% for tenants with more than 5M rows: the job times out. The owner pauses promotion (does not push on "because it's only 1%"), caps exports at 1M rows with a clear UI message as a mitigation, files the paging/chunking work, and posts a two-line status to the PM and lead: what happened, customer impact (12 tenants, retry succeeded under the cap), new date for the next stage. That message is ownership.

## Common Misconceptions

- **"Owning means doing everything myself."** It means making sure everything gets done, including pulling in other teams early.
- **"Done = merged."** Done is: rolled out, flag removed, metric checked.
- **"Feature flags replace testing."** Flags limit blast radius; they don't find bugs before customers do.
- **"1% is safe, so ignore small regressions."** 1% of an Azure-scale service can be thousands of tenants, and small signals at 1% become incidents at 100%.
- **"Rollback is the same as the kill switch."** Rolling back a binary goes through the deployment train and takes hours; flipping a flag should take minutes.

## Socratic Check

1. Your feature is at 25% and a partner team reports a 3% rise in their dependency's call volume from your service. Your own error rates look fine. Do you continue to 50%?
<details><summary>Answer</summary>Not yet. Your go/no-go criteria should include impact on downstream dependencies, not just your own errors; a 3% rise extrapolates to roughly 12% at 100%, which may breach their capacity or throttling limits. Hold at 25%, confirm with the partner team whether the extra load is expected and within budget, and add that signal to the criteria. Holding costs a few days; overloading a dependency can cause a cross-service incident.</details>

2. Why hash on tenant ID rather than picking a random number per request when bucketing?
<details><summary>Answer</summary>Per-request randomness makes the same customer flip between old and new behaviour, which is confusing, can corrupt state if the two paths write data differently, and makes incidents hard to attribute. Hashing a stable key gives sticky exposure: a tenant is consistently in or out, so you can compare cohorts and identify affected customers precisely.</details>

---

## Quick Summary
- Ownership at 61 covers spec → design → build → staged rollout → operate → close out, and the outcome, not only the code.
- Separate code deployment (rings, bake time) from feature exposure (flags).
- Flags: default off, fail safe, sticky bucketing, pre-written go/no-go criteria, fast kill switch, removal date.
- Telemetry, a TSG and dashboards exist before real traffic.
- Bad news goes out early, with a plan attached.

## Next Steps
- Practise: `/learn:practice End-to-End Feature Ownership`
- Quiz: `/learn:quiz End-to-End Feature Ownership`
