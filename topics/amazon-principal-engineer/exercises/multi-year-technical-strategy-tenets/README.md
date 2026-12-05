# Multi-Year Technical Strategy & Tenets — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Scenario · **Time:** ~60 min

## Scenario
You are the newly assigned principal engineer for a 120-engineer organization (14 teams) that runs a seller-facing platform: listings, pricing, inventory and payouts. Today:

- A shared relational database is read and written by 9 of the 14 teams. Any schema change needs a cross-team review that takes 3-6 weeks.
- Peak-season incidents: 4 of the last 6 Sev-1s started with one team's query load degrading the shared database.
- Each team has its own deployment pipeline; 5 teams still deploy manually once a week.
- Leadership wants to enter two new marketplaces in 18 months; today a new marketplace takes about 9 months of engineering.
- Two senior engineers have competing proposals: (A) "big rewrite" onto a new event-driven platform; (B) "fix in place" by scaling the database vertically and adding read replicas.

## Your task
- [ ] Write 4-5 ranked tenets for the organization's technical direction. For each, state the opposite tenet a reasonable team might hold.
- [ ] Write a current-state and a 3-year future-state paragraph with at least three measurable properties.
- [ ] Propose 3-4 phases. Each phase must deliver value on its own, state what is reversible, and include at least one kill criterion.
- [ ] State what the org will stop doing.
- [ ] Explain how your plan treats proposals A and B (adopt, reject, combine, hedge) and how you will bring both senior engineers along.

## Hints
<details><summary>Hint 1</summary>The pain points are coupling (shared database), blast radius (noisy queries) and lead time (marketplace launch). Which of these does vertical scaling fix, and which does it not?</details>
<details><summary>Hint 2</summary>An early phase that removes cross-team schema coupling or adds per-team query isolation can be valuable even if the event-driven future state is later revised.</details>

## What good looks like
- Tenets take sides on real tensions, are ranked and are usable by teams without you.
- Future state is measurable (for example, marketplace launch time, blast radius, deploy frequency).
- Phases deliver standalone value, put cheap reversible learning first and carry explicit kill criteria.
- A "stop doing" list exists.
- The plan respects what came before and gives both proposals a fair hearing, possibly using B as a hedge while A's riskiest assumption is tested.

## When you're done
Run `/learn:practice Multi-Year Technical Strategy & Tenets` in Claude Code and paste or point to your answer for feedback.
