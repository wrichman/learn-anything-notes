# Raising the Engineering Bar — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 63 → 64: Leading Across Teams → Raising the Engineering Bar
> **Level:** intermediate

---

## Positioning
At 63 you write excellent code and designs; at 64 you are expected to make the whole org's engineering better, so quality holds when you are not reviewing every change. That means setting standards people actually follow and steering tech-debt investment toward what costs the business most.

## Core Mechanism

### 1. Standards and reviews
**Standards that stick are few, written, explained and enforced by tooling.**

- **Write the why.** Each standard states the problem it prevents ("we had 3 incidents from unbounded retries"). Without the why, people follow the letter and miss the intent.
- **Automate before you police.** Move rules into analyzers, linters, build checks, PR policies and templates. A human reviewer should spend time on design, not formatting or missing null checks. Examples: required tests for changed code, banned APIs, mandatory feature flags for risky changes, dependency and secret scanning.
- **Paved roads.** Make the right way the easy way: service templates with telemetry, health checks and safe deployment built in. Adoption beats mandates.
- **Tiered rigor.** Not every change needs an architecture review. Define what triggers one (new service, new external dependency, data-model change, cross-team API) so reviews stay meaningful.

**Code review at principal level**
- Review for correctness, failure modes, operability (logs, metrics, alerts), security, and backward compatibility before style.
- Label comment severity: *blocking*, *should fix*, *nit*. Unlabelled comments all feel blocking.
- Explain reasoning and link to the standard, so the review teaches. Ask questions when unsure ("What happens if this call times out?").
- Review the review culture: turnaround time, PR size, rubber-stamping. Small PRs reviewed within a day beat big PRs reviewed thoroughly a week later.

**Design reviews**
- Hold them early, when changes are cheap; review the doc, not slides.
- Use a checklist: SLOs, failure modes and blast radius, dependencies, data and privacy, security threat model, deployment and rollback, cost, operability.
- Record decisions and action items; follow up.

**Learning from incidents**
- Blameless postmortems where repair items are prioritised and tracked; look for patterns across incidents (same root cause class in several teams) and turn them into standards or tooling.

### 2. Paying down tech debt strategically
Debt is not "code I dislike". It is something that taxes delivery, reliability, security or cost now, or creates a real risk.

- **Inventory and quantify.** For each item, estimate its interest: incidents caused, on-call hours, engineer-days lost per change, build minutes, cost, compliance risk. Use data (ICM incidents by root cause, build telemetry, PR cycle time).
- **Prioritise by interest × frequency vs cost to fix.** Debt in code nobody touches can wait; debt in the hottest path with weekly changes is expensive.
- **Distinguish deadlines.** Some debt has a hard date (an end-of-support runtime, a security or compliance requirement). That goes first regardless of ROI.
- **Fund it explicitly.** Common patterns: a steady capacity share (often 15–25%, varies by team), debt items attached to the feature work that touches that area, or a time-boxed focused effort for big items. Make the allocation visible in planning so it is not raided.
- **Pitch in business terms.** "Removing the legacy queue cuts on-call pages by ~40% and unblocks the region expansion" beats "we should refactor the queue".
- **Prevent new debt.** Each new debt item gets an owner and a tracking item; deliberate shortcuts are recorded with a revisit date.
- **Measure the payoff** after the work, so the next pitch is easier.

## Analogy
Raising the bar is like improving a city's building code rather than inspecting every house yourself. A good code is short, explains why each rule exists, and is enforced by inspections that happen automatically at permit time. Tech-debt strategy is deciding which old buildings to retrofit first: the ones people live in and that would fail in an earthquake, not the prettiest ones.

What it does not cover: building codes change slowly; engineering standards should be revised whenever incidents or new tooling show a rule is wrong or obsolete.

## Worked Example
An org of five teams has slow, inconsistent reviews and recurring incidents from config changes. You propose:

```text
Config Change Standard v1 (owner: you; review cadence: each semester)
Why: 5 of the last 12 Sev2s were config pushes with no staged rollout.
Rules:
  1. All config changes ship via the same safe-deployment rings as code.  [enforced: pipeline gate]
  2. Config schema validated at build time.                               [enforced: build check]
  3. Every flag has an owner and expiry date.                             [enforced: lint, warns at 90 days]
Not covered: emergency mitigations (follow the break-glass runbook; postmortem required).
```

Tech-debt prioritisation table presented at semester planning:

| Item | Interest (last 6 mo) | Fix cost | Priority |
|---|---|---|---|
| Legacy config push tool | 5 Sev2s, ~60 on-call hrs | 6 eng-wks | 1 |
| End-of-support runtime on worker | Hard deadline, security | 4 eng-wks | 1 (dated) |
| Flaky integration suite | ~20% PR reruns, ~1 day/wk lost | 3 eng-wks | 2 |
| Old logging wrapper | Annoying; rarely touched | 5 eng-wks | Backlog |

Review comment showing severity and teaching:

```text
[blocking] This retry loop has no cap or jitter. Under a downstream outage it multiplies
load ~5x (see Resilience Standard §2, and the March retry-storm postmortem). Suggest the
shared policy: max 3 attempts, exponential backoff with jitter, honour Retry-After.
[nit] Consider renaming `d` to `delay`.
```

## Common Misconceptions
- **"More rules raise the bar."** Too many rules get ignored; a few enforced rules with clear reasons work better.
- **"A principal should review every important PR."** That does not scale; build tooling, checklists and other reviewers.
- **"Tech debt should be paid down whenever there is time."** There is never time; it needs explicit, visible capacity and a business case.
- **"All debt is equal."** Debt in code that rarely changes and never pages anyone may never be worth fixing.
- **"Blameless means no accountability."** Repair items still have owners and dates; blameless focuses on systems, not people.

## Socratic Check
1. A team keeps violating the logging standard. What do you try before escalating to their manager?
<details><summary>Answer</summary>Check whether the standard explains its why and whether it is easy to follow. Add an analyzer or template so the right thing is automatic, pair with the team on one fix, and see if the standard itself is wrong for their case. Escalate only if the tooling and conversation fail.</details>

2. Your manager asks why you want 20% of capacity for tech debt. What should your answer contain?
<details><summary>Answer</summary>A ranked list of debt items with measured interest (incidents, on-call hours, lost engineer time, cost, deadlines), the expected payoff in business terms, a time frame, and how you will measure whether it worked.</details>

---

## Quick Summary
- Few standards, each with a clear why, enforced by tooling and paved roads.
- Reviews at this level focus on failure modes, operability, compatibility and teaching; label severity.
- Use incident patterns across teams to create new standards.
- Prioritise debt by measured interest and hard deadlines, not taste.
- Fund debt explicitly and pitch it in business terms; measure the payoff.

## Next Steps
- Practise: `/learn:practice Raising the Engineering Bar`
- Quiz: `/learn:quiz Raising the Engineering Bar`
