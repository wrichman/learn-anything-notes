# Leading Through Ambiguity — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 64 → 65: Principal SDE, Setting Direction → Leading Through Ambiguity
> **Level:** intermediate

---

## Positioning
Below principal, problems usually arrive framed: someone has already decided what to solve. At 65 you are handed the messy version ("our AI features are too expensive", "customers say we're unreliable") and expected to turn it into a clear problem, a decision and a plan, often before the data is complete.

## Core Mechanism

### Framing unclear problems
1. **Separate symptoms from the problem.** Collect what people are actually observing (escalations, ICM themes, cost spikes, customer quotes) before accepting anyone's proposed cause.
2. **Write the problem statement.** One or two sentences: who is affected, what outcome is wrong, how you would know it is fixed. "Enterprise tenants in two regions see p99 sign-in latency above SLO during business hours; success is p99 under target for 30 days." If you cannot write this, you are not ready to plan.
3. **Name the decision to be made and its owner.** Ambiguity often hides an unasked question ("are we optimizing for cost or latency?"). Make it explicit and identify who can decide it.
4. **Scope and non-scope.** Say what you are not solving. This is how you stop the problem growing to absorb every adjacent complaint.
5. **Map stakeholders and their definition of success.** Product, partner teams, SRE, finance and security often want different things; surface conflicts early.
6. **Decompose.** Break into workstreams with owners, and identify which pieces are known (execute), knowable (investigate with a timebox) and unknowable now (make a bet, design for change).

### Deciding with incomplete data
- **Decide how much information the decision deserves.** Reversible, low-cost decisions: decide with roughly 70% of the data you wish you had and correct later. Irreversible ones: invest in the specific data that would change the answer.
- **Ask "what would change my mind?"** List the evidence that would flip the decision. Gather that, and stop gathering anything else.
- **Timebox investigation** with a date for the decision, announced in advance. Analysis without a deadline is a way of avoiding the decision.
- **Make it reversible where you can**: feature flags, ring-based rollouts, pilots with one tenant or one region, two-phase migrations.
- **Write down assumptions** with a confidence level and a trigger to revisit. Separating "we know" from "we believe" protects you and your team when facts change.
- **Disagree and commit.** Once decided, give everyone a fair hearing, then commit and execute visibly. Revisit only when the stated triggers fire, not because someone re-argues.
- **Communicate confidence honestly.** "We are about 60% confident; we'll know by end of month" is more useful to leaders than false certainty.

### Leading the people, not just the problem
Ambiguity is stressful for teams. Provide structure: a clear owner per workstream, a regular cadence (weekly written update), a single doc of truth, and visible progress. Calm, specific communication is part of the job.

## Analogy
Leading through ambiguity is like navigating a ship in fog with a chart, a compass and a depth sounder. You cannot see the shore, but you can fix your position from what you do know, move at a speed that lets you correct course, and keep sounding for the signals that tell you you are wrong.

What it does not cover: a ship has one captain and a fixed destination. In an org, part of the work is getting many people to agree on where you are going, and the destination itself may change.

## Worked Example
Your CVP says: "Our Copilot feature's inference costs are out of control. Fix it." No one owns the problem across the five teams involved.

**Framing doc (first page)**
```
Problem: Inference COGS per active user for <feature> rose ~3x over two semesters,
         while usage rose ~1.5x. Target: return to <agreed cost/user> without
         degrading quality metrics below <threshold>.
Decision needed by Dec 20 (decider: CVP):
         Accept a quality trade-off for cheaper model routing, or fund caching/
         distillation work that takes ~2 semesters?
Known:     Token volume per request doubled after the context-expansion change (telemetry).
Knowable:  Cache-hit potential (2-week analysis of request similarity; owner: SDE A)
Unknown:   Future model price curves (treat as scenario, not forecast)
Not in scope: Pricing/licensing changes; other features' COGS
Assumptions: Quality eval set reflects real usage (confidence: medium; revisit if
             CSAT moves >2 pts)
Reversible first step: route 10% of low-complexity requests to smaller model behind flag;
                       measure quality + cost for 2 weeks
What would change our mind: cache-hit potential < 15% -> drop caching workstream
```
You run a weekly 30-minute sync with the five leads and publish a written update every Friday.

## Common Misconceptions
- **"I need all the data before deciding."** Waiting is itself a decision, usually the worst one. Match data-gathering to the decision's reversibility.
- **"Framing is a delay; start building."** Building against an unframed problem produces the wrong solution quickly.
- **"Showing uncertainty undermines my credibility."** Calibrated confidence with a plan to resolve it builds trust; false certainty destroys it when facts change.
- **"Disagree and commit means never revisiting."** It means revisiting only when the pre-agreed triggers fire.
- **"Ambiguity is the leader's problem, not the team's."** Teams need structure; giving it to them is part of leading.

## Socratic Check
1. Two senior engineers disagree about whether a latency problem is in the network or the storage tier, and have been debating for a week. How do you break the impasse?
<details><summary>Answer</summary>
Turn the debate into an experiment: ask each to state what evidence would prove them wrong, agree on a timeboxed measurement (e.g. distributed tracing breakdown of p99 requests over two days), name who decides when the data is in, and agree in advance what each outcome means for the plan. Possibly run both cheap mitigations in parallel if they are reversible.
</details>

2. Why is "what would change my mind?" more useful than "what else should we know?"
<details><summary>Answer</summary>
"What else should we know" has no end; there is always more data. "What would change my mind" identifies only the evidence that is decision-relevant, so investigation is bounded and targeted. Everything else is curiosity, not decision support.
</details>

---

## Quick Summary
- Turn symptoms into a written problem statement with success criteria, scope and non-scope.
- Name the real decision and its decider; split work into known, knowable and unknowable.
- Match data-gathering to reversibility; ask what would change your mind; timebox.
- Prefer reversible first steps and record assumptions with revisit triggers.
- Give the team structure and communicate calibrated confidence.

## Next Steps
- Practise: `/learn:practice Leading Through Ambiguity`
- Quiz: `/learn:quiz Leading Through Ambiguity`
