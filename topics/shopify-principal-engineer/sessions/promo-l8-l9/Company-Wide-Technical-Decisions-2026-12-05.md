# Company-Wide Technical Decisions — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L8 → L9: Principal Developer, Company-Wide Leverage → Company-Wide Technical Decisions
> **Level:** advanced

---

## Positioning
At L8 you make or broker decisions that affect several teams. At L9 your decisions set defaults for the whole engineering organization: which database, queue or observability vendor everyone uses, whether a capability is built in-house or bought, whether the monolith gains a new runtime. The skill is not being right more often than others; it is matching the weight of the process to the cost of being wrong, making the trade-offs explicit, and leaving a record that lets future developers understand and revisit the call.

## Core Mechanism

### 1. Build vs buy
- **Start from differentiation.** Ask whether the capability is part of what makes the product better for merchants. Core commerce logic (checkout, inventory, the merchant admin, platform APIs) usually justifies building; commodity capabilities (email delivery, CI runners, error tracking, HR systems) usually do not.
- **Compare total cost of ownership, not price.** Build: initial engineering, plus ongoing maintenance (often a significant fraction of the initial effort every year), on-call, security patching, and opportunity cost of the developers. Buy: license or usage fees that grow with scale, integration work, vendor management, and switching cost later.
- **Weigh control and risk.** Data residency and privacy obligations, the vendor's reliability during your peak season, whether you need features on your timeline, and what happens if the vendor is acquired or changes pricing.
- **Middle options exist.** Adopt open source and contribute back (the publicly described approach behind tools like packwerk), buy and wrap behind an internal interface, or buy now with a planned exit once scale changes the economics.
- **Wrap the boundary.** Whatever you choose, put a thin internal interface in front of it so the decision can be revisited without touching every caller.

### 2. Reversible vs irreversible decisions
- **Classify by cost of reversal.** A reversible ("two-way door") decision can be undone cheaply: a library choice behind an interface, a feature flag, a team-local tool. An irreversible ("one-way door") decision is expensive or impossible to undo: a public API contract that apps depend on, a primary datastore, a data model that merchants' data is written into, deleting data, a multi-year vendor contract.
- **Match process to door type.** Reversible: decide fast, close to the work, with a light record. Irreversible: wider consultation, written proposal, explicit alternatives, a pilot where possible, and a named final decision-maker.
- **Turn one-way doors into two-way doors.** Abstraction layers, dual writes during migration, versioned APIs with deprecation windows, feature flags and shadow traffic all reduce the cost of reversal. This is often the highest-leverage move a principal can make.
- **Beware the slow two-way door.** Treating every decision as irreversible stalls the organization; the cost of not deciding is real.
- **Disagree and commit.** Once a decision is made through a fair process, people who argued for other options support it; the record captures their concerns so they can be revisited with evidence.

### 3. Decision records
- **Architecture Decision Records (ADRs)** are short documents: context, decision, options considered, consequences, status. One decision per record.
- **Write the context you will forget.** Constraints, data, deadlines and who was consulted at the time. Future readers need to know why it made sense then, not just what was chosen.
- **State consequences honestly**, including the negative ones and what will be harder now.
- **Status and supersession.** Records are proposed, accepted, deprecated or superseded; a new record supersedes an old one rather than editing history.
- **Make them findable.** Store them next to the code or in one searchable place, linked from the affected components, so they survive reorganizations and remote, asynchronous work.
- **Revisit triggers.** Write the conditions under which the decision should be reopened (cost passes a threshold, a vendor fails an SLA, scale changes by 10x).

### Decision checklist
Problem and constraints; door type and why; options including "do nothing"; build/buy TCO over a stated horizon; risks (data, reliability at peak, lock-in); reversibility mitigations; decision-maker and consulted groups; consequences; revisit triggers; ADR written and linked.

## Analogy
Company-wide decisions are like a city's planning choices. Paint colour for a bench is a two-way door: let the parks team decide. Where the subway line runs is a one-way door: hold public consultation, survey, and publish the reasoning. Good planners also design for change, leaving space for a future station rather than pouring concrete over it.

What it does NOT cover: cities rarely buy their subway from a vendor that can change prices next year. Vendor lock-in, usage-based pricing and the option to contribute to open source have no clean civic analogue.

## Worked Example
The platform needs a feature-flag system used by every team. Options: keep the in-house library, buy a hosted vendor, or adopt an open-source system run in-house.

```text
ADR-0142: Feature flag platform                   Status: Accepted
Context
  - In-house flag library has no audit log, no percentage rollouts by shop, no UI.
  - ~all teams depend on flags for continuous deployment; evaluation is on the
    checkout hot path at peak.
  - Requirement: evaluation must work if the flag service is unavailable.
Door type
  - Evaluation SDK interface: two-way (internal wrapper).
  - Flag storage/vendor: mostly two-way if all calls go through the wrapper.
Options (3-year TCO, rough)
  A Extend in-house       build ~4 devs x 2 qtrs, then ~1.5 devs/year maintain
  B Hosted vendor         usage fees scale with evaluations; low maintenance;
                          hot-path dependency on a third party during peak
  C OSS, self-hosted      ~2 devs x 1 qtr integrate, ~1 dev/year operate
Decision
  C, behind an internal Flags interface; flags evaluated locally from a cached
  snapshot so checkout never blocks on the flag service.
Consequences
  + Audit log, shop-percentage rollouts, UI; no per-evaluation fees
  - We operate another system; we own upgrades and security patches
Revisit if
  - operating cost exceeds ~2 devs/year, or a vendor offers local evaluation
    with acceptable pricing at our evaluation volume.
Consulted: checkout, platform reliability, security, two product teams.
```

The key moves: the decision is made reversible by the wrapper, the peak-season risk shapes the architecture (local evaluation), and the revisit triggers are concrete.

## Common Misconceptions
- "Building is always cheaper because there's no license." Maintenance, on-call and opportunity cost often exceed license fees for commodity capabilities.
- "Buying is always faster." Integration, security review, data-residency work and migration can take as long as a small build.
- "Every company-wide decision needs a committee." Only irreversible ones need heavy process; slow decisions on two-way doors have their own cost.
- "ADRs should be updated as things change." Accepted records are history; write a new record that supersedes the old one.
- "Disagree and commit means stop raising concerns." It means support the decision while recording concerns and revisit triggers so they can be raised with evidence.

## Socratic Check
1. A team proposes adopting a new primary datastore for a high-traffic domain because "we can always migrate back". How do you respond?
<details><summary>Answer</summary>Challenge the door type. Once production data and many callers depend on a primary datastore, migrating back is a multi-quarter project, so it is effectively one-way. Ask for a written proposal with alternatives, a pilot on a non-critical workload, an abstraction boundary, dual-write or backfill plans, and peak-season operational readiness before committing.</details>

2. Two senior developers disagree about building vs buying an observability stack, and the debate has run for six weeks. What do you do?
<details><summary>Answer</summary>Make the decision process explicit: name the decision-maker and deadline, put both cases into one document with a shared TCO horizon and criteria (differentiation, cost, peak reliability, data residency, lock-in), identify whether the choice can be made reversible (e.g. a vendor-neutral instrumentation layer), decide, record it in an ADR with revisit triggers, and ask both to commit.</details>

---

## Quick Summary
- Build what differentiates the product; buy or adopt commodity capabilities, comparing total cost of ownership, not price.
- Classify decisions by cost of reversal and match the process to the door type.
- Invest in making one-way doors reversible: wrappers, versioning, flags, dual writes.
- Record decisions in short ADRs with context, options, consequences and revisit triggers.
- Name a decision-maker, decide, and commit.

## Next Steps
- Practise: `/learn:practice Company-Wide Technical Decisions`
- Quiz: `/learn:quiz Company-Wide Technical Decisions`
