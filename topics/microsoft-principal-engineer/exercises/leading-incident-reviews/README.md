# Leading Incident Reviews — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
You are asked to lead the postmortem for last Tuesday's Sev2 in your team's API service. Raw notes from the ICM ticket and bridge chat:

```text
13:58 Deployment of build 1.42 starts Ring 1 (one region)
14:06 Build reaches Ring 2 (6 regions). Health check passed (it only checks /ping)
14:10 p99 latency rises from 180 ms to 2.4 s in Ring 2 regions; 7% of calls time out
14:22 Partner team pages us via ICM: "your API is timing out"
14:25 On-call acknowledges, starts looking at the database
14:40 Someone notices build 1.42 added a synchronous call to a new token service on every request
14:44 Decision to roll back; rollback takes 23 min because it must re-run the full pipeline
15:07 Rollback complete; latency normal
Chat note: "Dev who wrote it should have known the token service isn't cached. Needs to be more careful."
```

## Your task
- [ ] Write the blameless timeline with TTD and TTM marked, the detection source, and an impact statement.
- [ ] Rewrite the chat note into blameless contributing factors (at least four).
- [ ] Write 4-6 repair items covering prevent, detect, mitigate and blast radius, each with owner role, due date and a verifiable definition of done.
- [ ] Write a 3-sentence opening you would say as facilitator to set the tone of the meeting.

## Hints
<details><summary>Hint 1</summary>Ask why Ring 1 didn't catch it, why the health check passed, why a partner detected it, and why rollback took 23 minutes. Each "why" is a contributing factor.</details>
<details><summary>Hint 2</summary>Rank your repairs on the hierarchy: eliminate > automate guardrail > detect > document > "be careful". "Be careful" should not appear.</details>

## What good looks like
- The timeline is factual and shows TTD (~12 min, partner-detected) and TTM (~57 min).
- No individual is blamed; factors describe system conditions (shallow health check, no latency gate, slow rollback, missing caching guidance in review).
- Repair items are mechanisms with one owner each, dates and testable done criteria.
- At least one item reduces blast radius (e.g. longer bake time or latency-based gates between rings).
- The facilitator opening sets blameless norms and the goal of the meeting.
- A follow-up mechanism for tracking repairs is named (ops review, backlog link to the incident).

## When you're done
Run `/learn:practice Leading Incident Reviews` in Claude Code and paste or point to your answer for feedback.
