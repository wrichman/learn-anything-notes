# Mechanisms Over Good Intentions — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Scenario · **Time:** ~50 min

## Scenario
You are a principal engineer across an organization of 18 service teams. Reviewing the last three quarters of COEs, you find these recurring action items:

- "Teams should set timeouts on all downstream calls." (appears in 6 COEs)
- "Remember to load test before peak." (4 COEs)
- "Be careful with config changes; double-check values." (5 COEs)
- "Owners should keep dependency lists up to date." (3 COEs)

Data you have: 9 of the 26 Sev-2s were linked to config changes deployed without validation; 6 involved missing or default (infinite) timeouts. A previous initiative, a wiki page titled "Timeout best practices", has been viewed 40 times in a year. Teams already attend a weekly operational review. Several team leads complain that "every COE adds another checklist".

## Your task
- [ ] For the config-change and timeout problems, design a complete mechanism each: tool, adoption, inspection, exception path, owner, and the input and output metrics you will track.
- [ ] For the other two items, decide whether they deserve a mechanism now, a lighter fix, or nothing. Justify with cost and data.
- [ ] Explain why the wiki page failed, in terms of the tool / adoption / inspection loop.
- [ ] Describe the pilot plan for one of your mechanisms: which teams, how long, and what would make you change or abandon it.
- [ ] Propose one existing mechanism or checklist you would retire or merge to respond to the "too many checklists" complaint.

## Hints
<details><summary>Hint 1</summary>Config changes can be validated by schema and deployed through the same staged pipeline as code. Timeouts can be defaulted in a shared client library rather than requested of each team.</details>
<details><summary>Hint 2</summary>Attach inspection to the weekly operational review you already have; do not invent a new meeting.</details>

## What good looks like
- Each mechanism has all three parts and makes the right thing the default.
- Metrics distinguish inputs (coverage) from outputs (incidents prevented or detected).
- Hard gates are reserved for high-risk properties, with a time-limited exception path.
- Prioritization reflects data and cost to teams; not every lesson becomes a mechanism.
- Ownership is handed to a team, and something is retired to keep the overall burden reasonable.

## When you're done
Run `/learn:practice Mechanisms Over Good Intentions` in Claude Code and paste or point to your answer for feedback.
