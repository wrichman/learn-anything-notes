# Communicating with Executives — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 64 → 65: Principal SDE, Setting Direction → Communicating with Executives
> **Level:** intermediate

---

## Positioning
Principal engineers are frequently the technical voice in LT reviews, planning and incident reviews with Partner and CVP-level leaders. Setting direction only works if executives understand your recommendation, the trade-offs and the risk quickly enough to make a decision.

## Core Mechanism

### What executives need
Executives are context-switching across many topics; they have minutes, not hours, for yours. They need to know:
1. **What do you need from me?** (decision, funding, unblock, awareness)
2. **What do you recommend and why?**
3. **What are the trade-offs and risks, and how confident are you?**
4. **What happens if we do nothing?**

They usually do not need the implementation details unless they ask, but you must have them ready.

### The one-page summary
Structure it **bottom line up front (BLUF)**, often following the Minto pyramid: conclusion first, then the supporting arguments, then evidence.
- **Title that states the ask** ("Decision needed: fund cell architecture, 6 engineers for 2 semesters").
- **Bottom line** (2-3 sentences): recommendation and the ask, with the deadline.
- **Context** (3-4 bullets): why now, quantified in business terms: customer impact, revenue or COGS, risk, SLO.
- **Options** (2-3, including do nothing) with cost, benefit and risk in a compact table.
- **Recommendation and rationale.**
- **Risks and mitigations**, with a confidence level.
- **Next steps** with owners and dates.
- Appendix or links for detail.

Translate engineering metrics into business ones: "p99 latency" becomes "the slowest 1% of sign-ins, which are concentrated in our largest enterprise customers"; "reduce Sev2s" becomes "fewer customer-visible outages and less on-call load". Use numbers, not adjectives.

### Presenting trade-offs and risk
- **Make the trade-off explicit.** Every option costs something: time, money, reliability, scope. "Option B ships one semester later but avoids a migration we would otherwise repeat in 2028."
- **Show your work on risk**: likelihood, impact, mitigation, owner, and what would trigger escalation. A simple risk table beats paragraphs.
- **State confidence honestly** ("high confidence on cost, medium on timeline because it depends on partner team X").
- **Do not hide bad news.** Raise it early with a plan. Executives react far worse to surprises than to problems.
- **Do not present a menu without a recommendation.** You are paid for judgment; say what you would do. Respect that the decision is theirs.

### In the room
- Lead with the ask in the first minute; expect to be interrupted.
- Answer the question asked, briefly; "I don't know, I'll follow up by Thursday" is fine.
- Pre-wire: brief the exec's staff or chief of staff and key peers beforehand so the meeting is about deciding, not discovering.
- Follow up in writing with the decision and next steps the same day.

## Analogy
An executive one-pager is like a pilot's approach briefing: destination, key risks, decision points and the go-around plan, in a minute, because the listener must act on it.

What it does not cover: a pilot's briefing goes to a peer with shared vocabulary. Executives may lack your technical context, so you must also translate into business impact.

## Worked Example
**One-page summary**
```
DECISION NEEDED BY DEC 15: Approve 6 engineers for 2 semesters to move the Scheduler
to an isolated-cell architecture.

Bottom line: Shared-pool contention causes ~4 in 10 of our Sev2s and is our largest
COGS growth driver. Cells remove that failure class and cut cost per job meaningfully
by 2028. Recommend Option B.

Context
- 3 partner teams forecast 5x load by FY28; the shared pool cannot scale linearly
- Contention incidents drove 2 executive escalations from top customers this year
- Cost per job up ~20% YoY at ~35% utilization

Options                       Cost            Benefit                     Key risk
A. Do nothing                 0 new eng       none                        incidents grow with load
B. Cells, phased (recommend)  6 eng x 2 sem   removes top incident class  partner migration pace
C. Bigger shared pool         capacity spend  short-term relief           cost grows, problem returns

Risks: Partner migration slips (medium). Mitigation: top 5 tenants first, migration
tooling owned by us, sequencing agreed with partner leads. Check at end of semester 1.
Confidence: high on incident reduction (pilot data), medium on cost savings.

Next steps: staffing confirmed by Dec 15 (GEM); pilot region live by Mar 1 (tech lead).
```

## Common Misconceptions
- **"Executives want the full technical detail to trust me."** They want a clear recommendation and evidence you have the detail; offer it on request.
- **"Presenting options neutrally is more respectful."** Without a recommendation you push your job onto them.
- **"Mentioning risks makes the proposal look weak."** Unstated risks that materialize later damage credibility much more.
- **"The meeting is where the decision happens."** Decisions are mostly shaped by pre-reads and pre-wiring; the meeting confirms.
- **"Good news first, bad news at the end."** Lead with what matters most to the decision, even if it is bad news.

## Socratic Check
1. Your CVP has 10 minutes and asks "why should I care?" about your proposal to rewrite a storage layer. What is a strong first answer?
<details><summary>Answer</summary>
A business-impact sentence with numbers, tied to something they own: e.g. "It removes the cause of a large share of last year's customer-visible outages and stops COGS growing faster than revenue; without it, we likely miss the reliability goal for our largest customers next year." Then the ask.
</details>

2. Midway through a program you learn the timeline will slip by a semester. How do you communicate it?
<details><summary>Answer</summary>
Promptly and in writing, before the exec hears it elsewhere: the new date, the cause, what you have already done, options to recover (e.g. cut scope, add people, accept the slip) with trade-offs, your recommendation, and what you need from them. Then confirm the decision in a follow-up.
</details>

---

## Quick Summary
- Executives need the ask, the recommendation, trade-offs, risk and the cost of doing nothing.
- Write one-pagers BLUF, with options in a compact table and business-impact numbers.
- Always recommend; state confidence; surface bad news early with a plan.
- Pre-wire before the meeting and follow up in writing after.

## Next Steps
- Practise: `/learn:practice Communicating with Executives`
- Quiz: `/learn:quiz Communicating with Executives`
