# Customer & Business Impact — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
Your team owns the API that customers use to export large datasets from a managed analytics service. You have two candidate projects for next semester and capacity for one:

- **A. New compression engine:** about 35% less egress bandwidth and storage per export. Engineers are excited about it.
- **B. Resumable exports:** today, exports over 2 hours fail entirely on any transient error. Telemetry shows about 6% of large exports fail and are retried from scratch; support logs about 50 cases a month on this, and two enterprise customers have flagged it as a blocker for moving more workloads.

You also need to write the Connect impact bullet for last semester, when you led a caching change that cut the API's server-side p99 latency by 40%.

## Your task
- [ ] For each project, write the chain from work → system outcome → customer outcome → business result, and state what data you would still need.
- [ ] Recommend one project with an impact-per-effort argument, and say what you would tell the team that wanted the other.
- [ ] Write the measurement plan for your chosen project: primary metric, baseline, target, guardrail metric, and how you will attribute the effect (rollout design).
- [ ] Write the Connect bullet for the caching work. Decide honestly what you can claim if you only have server-side latency data.

## Hints
<details><summary>Hint 1</summary>Compression also has real business value (COGS, egress cost). Quantify both sides in money or customer terms before choosing; "engineers are excited" is not an argument either way.</details>
<details><summary>Hint 2</summary>Server-side p99 is an engineering outcome. To claim customer impact you need something closer to the customer: client-side latency, success rate, support cases or adoption.</details>

## What good looks like
- Both chains are explicit and separate output, outcome and impact.
- The recommendation weighs customer pain, revenue/blockers and COGS with numbers or clear assumptions.
- The measurement plan defines metric, baseline and target before building and uses flags or rings to attribute.
- A guardrail metric is included (for example cost per export or error rate).
- The Connect bullet follows "did X, resulting in Y, for Z", names your specific role and credits partners, and does not overclaim.

## When you're done
Run `/learn:practice Customer & Business Impact` in Claude Code and paste or point to your answer for feedback.
