# Leading Through Ambiguity — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
Your Partner-level leader forwards a thread with the message: "Large customers keep telling account teams we're 'unreliable'. I want a plan in three weeks." There is no specific incident attached. Looking around you find:
- Overall availability SLOs for your four services have been met for six months.
- Support cases tagged "reliability" are up, mostly from tenants in one geography.
- A recent change moved some tenants to a new deployment ring with faster rollouts.
- Two teams think the problem is client-side retries; one thinks it is a dependency's throttling; account teams think it is communication during incidents.

## Your task
- [ ] Write a **problem statement** (2-3 sentences) with a measurable definition of success.
- [ ] List what is **known, knowable (with a timeboxed investigation and owner), and unknown**.
- [ ] State the **decision(s)** leadership will need to make, who decides, and by when.
- [ ] For each competing hypothesis, write **what evidence would confirm or rule it out**, and propose one reversible first step.
- [ ] Draft the first **weekly written update** you would send to the leader and the involved teams.

## Hints
<details><summary>Hint 1</summary>SLOs met while customers feel unreliability often means you are measuring the wrong thing (aggregate vs per-tenant, server-side vs client-observed, or availability vs correctness/latency).</details>
<details><summary>Hint 2</summary>"Communication during incidents" is a legitimate hypothesis. A good framing does not dismiss non-technical causes.</details>

## What good looks like
- Problem statement is specific about who is affected and how success is measured.
- Investigations are timeboxed with named owners and a decision date.
- Hypotheses have disconfirming evidence, not just supporting evidence.
- At least one reversible step (e.g. per-tenant SLI dashboards, pausing the ring change for affected tenants) is proposed.
- The update states confidence levels honestly and is readable in under two minutes.

## When you're done
Run `/learn:practice Leading Through Ambiguity` in Claude Code and paste or point to your answer for feedback.
