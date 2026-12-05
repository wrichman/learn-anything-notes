# One-Way & Two-Way Door Decisions — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L6 → L7: Principal SDE, Org-Wide Direction → One-Way & Two-Way Door Decisions
> **Level:** advanced

---

## Positioning
At L6 you make good decisions for your team's systems. At L7 the scarce resource is the organization's decision speed: too much process on small decisions slows everyone, too little process on big ones creates multi-year damage. Amazon's public shareholder letters describe this as Type 1 decisions ("one-way doors": consequential and hard or impossible to reverse) and Type 2 decisions ("two-way doors": changeable and reversible). The principal's job is to classify decisions correctly, push two-way doors down to the people closest to the work, slow down only on real one-way doors, and make sure that once a decision is made, people commit to it even if they disagreed.

## Core Mechanism

### 1. Reversibility
- **Ask "what does it cost to undo, and who pays?"** Reversibility is a spectrum measured in time, money, customer trust and engineering effort, not a yes/no label.
- **Typical two-way doors:** feature flags, internal API shapes with one consumer, choice of library inside a service, dashboard layouts, team process experiments, most config values.
- **Typical one-way doors:** public API contracts and SDK shapes customers code against, data model and partition key choices at scale, deleting data, security or privacy commitments, pricing promises, multi-year vendor contracts, organizational boundaries that encode ownership.
- **Many one-way doors can be converted into two-way doors.** Version the API, put the new path behind a flag, dual-write before cutting over, pilot with one cell or one region, keep the old system warm. Often the most valuable principal contribution is not making the big decision but redesigning it so it becomes reversible.
- **Speed matters on two-way doors.** The shareholder letters describe making most decisions with around 70% of the information you wish you had; waiting for 90% is usually slower than being wrong and correcting.
- **Watch for hidden one-way doors.** Data that customers see, emails sent, money moved and trust lost cannot be rolled back by a deploy.

### 2. Disagree and commit
- **The principle:** "Have Backbone; Disagree and Commit" is a public Amazon Leadership Principle. Leaders challenge decisions when they disagree, even when doing so is uncomfortable, and once a decision is made they commit wholly.
- **Disagreement must be specific and on time.** State the risk, the data and what would change your mind before the decision, in writing if it matters.
- **Commit means executing as if it were your idea.** No slow-walking, no "I told you so" telemetry. If new data appears, raise it through the decision process rather than undermining it.
- **It works in both directions.** A principal can also disagree with a team and still let them proceed on a two-way door, committing to help it succeed, because the cost of being wrong is low and their ownership matters.
- **It is not for everything.** Disagree and commit does not apply to ethical, legal or safety issues; those are escalated, not committed to.

### 3. Decision records
- **Write down consequential decisions.** A decision record (often called an ADR, architecture decision record) captures: context, the decision, options considered, door type and reversal cost, who decided, who disagreed and why, and revisit triggers.
- **Records make disagreement safe.** Dissent recorded with its reasoning is respected later, and the team can check whether the risk materialized.
- **Records enable reversals.** If a revisit trigger fires ("if write latency exceeds 50 ms p99 at 2x current load"), the team knows to reopen the decision without relitigating history.
- **Keep them short and findable.** One page in the repository or the team's design space beats a perfect document nobody can locate.

### Door-classification checklist
What breaks if we are wrong; time and cost to reverse; who outside the team is affected (customers, other teams); can we add a flag, version, pilot or dual-run to make it reversible; who should decide (closest owner for two-way, wider review for one-way); revisit trigger.

## Analogy
Two-way doors are like moving furniture in your own house: try it, live with it, move it back. One-way doors are like knocking down a load-bearing wall: get the structural engineer, measure twice, and consider putting in a temporary beam (a reversibility mechanism) first.

What it does NOT cover: furniture has no users; in software even "reversible" changes can leak into customer behaviour, data and expectations, so the cost of reversal must be checked rather than assumed.

## Worked Example
A team proposes switching their service's primary datastore. A principal reframes the decision:

```text
DECISION RECORD: Order history store migration
Context: current store hits partition throughput limits at 1.6x peak.
Decision: migrate order-history reads/writes to a new key-value store.
Door type (as proposed): ONE-WAY. Big-bang cutover, old store
  decommissioned in same quarter, new partition key chosen up front.
Reframed to: TWO-WAY until step 4.
  1. Dual-write behind flag; reads stay on old store. (reverse: flip flag)
  2. Shadow-read compare for 4 weeks; mismatch rate < 0.01%.
  3. Shift reads per cell, 1 -> 10 -> 100%. (reverse: per-cell flag)
  4. Stop dual-write, decommission old store after 60 days. ONE-WAY.
Options considered: scale current store (rejected: limit is per-partition,
  not cluster); shard current store (kept as fallback until step 3).
Disagreement: storage team lead prefers sharding; risk recorded: new store
  adds an unfamiliar on-call surface. Committed with mitigation: runbook +
  2 game days before step 3.
Revisit trigger: p99 write latency > 50 ms at 1.5x peak during step 2.
Decider: owning team, with principal and storage team review at step 4.
```

## Common Misconceptions
- "Big decisions are one-way doors." Size is not reversibility; a large change behind a flag can be a two-way door, and a small data deletion can be one-way.
- "Disagree and commit means don't argue." It means argue clearly and early, then commit fully.
- "Two-way doors don't need documentation." They need less ceremony, but significant ones still deserve a short record so reversal is informed.
- "Senior people should decide everything important." Two-way doors are faster and better decided by the owners closest to the problem.
- "Committing means hiding your concerns." Concerns are recorded; commitment governs behaviour after the decision.

## Socratic Check
1. A team wants to rename fields in a public REST API to make it "cleaner". Is this a one-way or two-way door, and how could you make it safer?
<details><summary>Answer</summary>One-way as proposed: customers have code bound to the existing fields, and breaking them costs trust and support. Make it reversible by adding a new API version or additive aliases, keeping the old fields working with a long deprecation period, measuring usage of old fields, and only removing them (the remaining one-way step) when usage is near zero and communicated.</details>

2. You disagreed with a design choice, recorded your concern, and the owning team proceeded. Three months later your predicted risk appears in a minor incident. What do you do?
<details><summary>Answer</summary>Help mitigate first, without blame. Then use the decision record's revisit trigger or the incident review to reopen the decision with the new data. Do not say "I told you so"; the value of having recorded dissent is that the team can now decide with evidence, and your credibility grows from having helped, not from having been right.</details>

---

## Quick Summary
- Classify decisions by the cost and time to reverse, not by their size.
- Move fast and delegate on two-way doors; slow down and widen review on one-way doors.
- Convert one-way doors into two-way doors with flags, versions, dual-runs and pilots.
- Disagree specifically and early; once decided, commit fully, except on ethical, legal or safety issues.
- Decision records capture options, dissent and revisit triggers so decisions can be reopened with evidence.

## Next Steps
- Practise: `/learn:practice One-Way & Two-Way Door Decisions`
- Quiz: `/learn:quiz One-Way & Two-Way Door Decisions`
