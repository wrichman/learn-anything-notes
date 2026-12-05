# Influencing Without Authority — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 63 → 64: Leading Across Teams → Influencing Without Authority
> **Level:** intermediate

---

## Positioning
Most of a Principal engineer's impact happens through teams they do not manage and engineers who do not report to them. The 64 bar is that partner teams change their plans because of your reasoning, and you can show it in Connects with concrete decisions you drove.

## Core Mechanism

### 1. Building consensus
Consensus is not unanimity. It means the people who must act understand the decision, had a real chance to shape it, and commit to it even if they would have chosen differently ("disagree and commit").

- **Map the stakeholders before the proposal.** For each partner team, list: what they own, what they are measured on (their OKRs, their on-call pain, their roadmap), who decides, and who influences the decider. Engineering leads, PMs and the partner's EM often matter as much as the architect.
- **Pre-wire.** Have 1:1s before any big meeting. Nobody should see the proposal for the first time in a group review. Ask: "What would make this a no for you?" Fold their concerns into the doc and credit them.
- **Lead with the shared problem, not your solution.** Agree on the problem statement and the success metric first; solution debates go much faster once the goal is shared.
- **Make it cheap to say yes.** Offer to write the first PR, the migration tooling or the runbook. Reduce their cost, schedule the work against their planning cycle (semester/quarterly planning), and phase it so the first step is small.
- **Trade, do not just ask.** What does the partner team gain? Fewer incidents, a removed dependency, a capability they wanted.
- **Separate decision rights.** Use an explicit model (for example, a DRI who decides, people consulted, people informed). Write down who decides when consensus fails, and agree on that before the argument starts.
- **Escalate cleanly when needed.** Escalation is a tool, not a failure. Escalate jointly: a shared one-page summary of options and trade-offs, written with the other side, sent to the common leader. Never surprise a peer by escalating behind them.

### 2. Written proposals
At Microsoft, design docs, one-pagers and architecture review decks are how decisions spread across time zones and org boundaries. A good written proposal does work when you are not in the room.

Structure that works:
1. **TL;DR / ask** – the decision you need, from whom, by when.
2. **Context and problem** – with data (incident counts, latency, cost, customer asks).
3. **Goals and non-goals** – non-goals prevent scope fights.
4. **Options considered** – at least two real alternatives plus "do nothing", each with honest pros and cons. Showing you took the alternatives seriously builds trust.
5. **Recommendation and why.**
6. **Impact on each partner team** – what they must do, cost in engineer-weeks, and what they get.
7. **Risks, rollout, rollback.**
8. **Open questions** – with owners.
9. **Decision log** – who agreed, date, dissent recorded.

Writing habits:
- Put the conclusion first; busy leaders read the top 20%.
- Quantify: "3 Sev2s in 6 months traced to X" beats "X is fragile".
- Steelman objections in the doc itself.
- Use comments in the shared doc as a pre-review; resolve each one visibly.
- Keep it short; push detail to appendices.

## Analogy
Influencing without authority is like being a trail guide for a group of experienced hikers who do not have to follow you. They follow if you know the terrain, explain why this route, listen when someone spots a hazard, and carry some of the load yourself.

What it does not cover: hikers share one destination. Partner teams often have different, competing goals, so part of the job is finding or creating the shared goal.

## Worked Example
You want three teams to adopt a shared retry and throttling library after repeated retry storms.

Stakeholder map (excerpt):

| Team | Measured on | Likely objection | What they gain |
|---|---|---|---|
| Gateway | p99 latency, availability | "Another dependency in the hot path" | Fewer retry storms (2 of their last 4 Sev2s) |
| Billing | correctness, quarter-end deadlines | "No capacity this semester" | We write the integration PR |
| Notifications | cost | "Our backoff is fine" | Shared telemetry and dashboards |

Proposal TL;DR as sent:

```text
Ask: Approve adoption of the shared resilience library by Gateway, Billing and
Notifications, decision at the Jan 14 architecture review (DRI: Gateway arch lead).

Why: 4 of the last 9 cross-service Sev2s were retry amplification. Each team has its
own backoff logic; none honours Retry-After consistently.

Cost to you: Gateway ~2 eng-weeks; Billing ~0 (our team writes and owns the PR until
GA); Notifications ~1 eng-week. Phased: Gateway first, behind a flag.

Options: (A) shared library [recommended], (B) per-team fixes with a shared spec,
(C) do nothing. B was considered seriously; it is cheaper now but drifts again.

Open: Gateway's concern on allocation overhead -> benchmark attached, p99 +0.1 ms.
```

Before the review, the author had 1:1s with all three leads; the benchmark came from Gateway's concern.

## Common Misconceptions
- **"The best technical argument wins."** Arguments win when they address what the other team is measured on.
- **"Consensus means everyone agrees."** It means everyone commits; dissent is recorded and the decider is explicit.
- **"Escalation means I failed."** Joint, transparent escalation with clear options is a normal way to resolve real trade-offs.
- **"A longer doc is a more convincing doc."** Length hides the ask. Lead with the decision.
- **"Influence is about being persuasive in meetings."** Most of it happens before the meeting, in 1:1s and written comments.

## Socratic Check
1. A partner lead says, in the review, "We don't have capacity this semester." What should you have done earlier, and what can you do now?
<details><summary>Answer</summary>Earlier: pre-wire with that lead, learn their planning cycle and cost, and bring the work into their planning. Now: offer to reduce their cost (your team writes the change), phase the work so the first step fits, or agree a date in next planning and record the decision and dependency.</details>

2. Why include "do nothing" and a strong rejected option in your proposal?
<details><summary>Answer</summary>It shows reviewers you evaluated the space honestly, gives them the comparison they would otherwise raise, and makes your recommendation more credible. "Do nothing" also forces you to quantify the cost of the status quo.</details>

---

## Quick Summary
- Map stakeholders by what they own and how they are measured; pre-wire before any group review.
- Agree the problem and success metric before debating solutions.
- Make yes cheap: carry part of the cost, phase the work, align with planning cycles.
- Written proposals: ask first, options with honest trade-offs, per-team impact, decision log.
- Make decision rights explicit; escalate jointly and transparently when consensus fails.

## Next Steps
- Practise: `/learn:practice Influencing Without Authority`
- Quiz: `/learn:quiz Influencing Without Authority`
