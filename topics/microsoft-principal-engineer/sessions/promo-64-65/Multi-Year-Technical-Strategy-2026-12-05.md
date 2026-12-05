# Multi-Year Technical Strategy — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 64 → 65: Principal SDE, Setting Direction → Multi-Year Technical Strategy
> **Level:** intermediate

---

## Positioning
At 64 you deliver large cross-team projects well; at 65 (Principal SDE) you are expected to decide *which* projects should exist two to three years out and get an org to commit to them. A written, defended technical strategy is usually the clearest evidence that you set direction rather than execute someone else's.

## Core Mechanism

### What a strategy is (and is not)
A useful definition, borrowed from Richard Rumelt: a strategy has a **diagnosis** (what is actually going on and why it matters), a **guiding policy** (the approach you will take, which rules out other approaches) and **coherent actions** (the concrete moves that follow). A list of goals ("be the most reliable storage service") is not a strategy; neither is a backlog.

### The vision doc
A vision doc describes the end state 2-3 years out and why it is worth getting to. A strong one, typically 4-8 pages, contains:
- **Context and diagnosis** - the forces acting on the system: customer demand curves, cost trends, incident themes, platform shifts (e.g. a move to a shared Azure platform service), regulatory changes. Back each with data: Kusto queries over telemetry, ICM incident clustering, COGS trends, support case volume.
- **North star** - a crisp description of the target state, readable by a partner team in two minutes. Often one diagram plus a paragraph.
- **Principles / guiding policy** - the rules that resolve future arguments ("tenants are isolated by default", "no new per-region bespoke deployments"). Good principles say no to something plausible.
- **Non-goals** - what you are explicitly not doing. This is where most of the alignment value lives.
- **Options considered** - the alternatives you rejected and why, so reviewers do not relitigate them.
- **Open questions and risks** - stated honestly; this builds credibility with skeptical reviewers.

### Roadmaps and bets
Translate the vision into a roadmap with **horizons**:
- **Now (0-6 months):** committed, staffed, with owners and milestones in the team's planning tool (often Azure DevOps).
- **Next (6-18 months):** planned, sequenced, with dependencies on partner teams named.
- **Later (18-36 months):** directional bets, stated as hypotheses.

Treat the uncertain items as **bets**, not commitments. Each bet has:
1. a hypothesis ("moving metadata to a partitioned store removes the top incident class"),
2. a cost/staffing envelope,
3. leading indicators you will check and a date to check them,
4. a kill or pivot criterion decided *in advance*.

Make bets reversible where possible: prototype, pilot in one region or ring, then scale. Sequence so each milestone delivers standalone value - if funding is cut after year one, the org should still be better off.

### Getting an org to adopt it
- Socialize before you publish: 1:1 pre-reads with the partner architects and the engineering managers whose roadmaps change. No surprises in the formal review.
- Tie it to the planning cycle. In practice, strategy that is not reflected in semester/annual planning and headcount allocation does not happen. Bring the doc to planning, not after it.
- Get an explicit sponsor (typically a Partner/CVP-level leader) and a decision record of what was agreed.
- Revisit on a cadence (e.g. each semester): score the bets against their indicators, publish what changed and why. A strategy that never updates is either perfect or ignored.

### Checklist
- [ ] Diagnosis backed by data, not opinion
- [ ] Principles that rule out real alternatives
- [ ] Explicit non-goals
- [ ] Roadmap with horizons and named owners for "Now"
- [ ] Bets with indicators and kill criteria
- [ ] Sponsor and planning-cycle hook
- [ ] Review cadence

## Analogy
A multi-year strategy is like a city's master plan. It zones land (principles), lays trunk roads and water mains first (foundational investments), leaves districts to individual builders (teams), and is revised when the population grows differently than forecast.

What it does not cover: city plans change slowly and builders cannot easily opt out. Software orgs reorganize, budgets shift every semester, and teams can quietly ignore your doc. Your plan needs active selling and frequent re-scoring, which a zoning code does not.

## Worked Example
You are a 64 on a platform team running a multi-tenant job-scheduling service used by ~40 internal teams across many Azure regions. ICM shows the top Sev2 theme for two years has been noisy-neighbor throttling; COGS is growing faster than usage.

**Vision doc outline: "Scheduler 2028: Isolated, Elastic, Cheaper per Job"**
```
1. Diagnosis
   - 38% of Sev2 incidents in the last 4 semesters trace to shared-pool contention (ICM query linked)
   - Cost per 1k jobs up ~20% YoY while utilisation sits ~35% (capacity dashboards)
   - Three large partners plan 5x load growth (their planning docs, linked)
2. North star (2028)
   - Every tenant runs in an isolated cell; cells are cattle, created by automation
   - Cost per 1k jobs down meaningfully vs today
3. Principles
   - Isolation by default; shared pools only for opt-in batch
   - No region-specific code paths
   - Every capability ships behind safe deployment rings
4. Non-goals
   - Not building a general workflow engine
   - Not migrating partners' job definitions for them
5. Roadmap
   Now:   cell prototype in 1 region; capacity telemetry v2 (owner: <senior SDE>)
   Next:  migrate top 5 tenants; automate cell creation
   Later: retire shared pool for interactive workloads (BET)
6. Bets
   Bet A: cells cut contention incidents >50% for migrated tenants
          Check: end of next semester. Kill if <20% and cost per job rises.
7. Options rejected: bigger shared pool; per-tenant clusters (too costly)
8. Risks/open questions: partner migration appetite; quota for cell overhead
```
Before the formal review you walk the doc through with the three largest partner teams' architects and your GEM, adjust non-goals after their feedback, then present it in planning with a staffing ask for the "Now" items.

## Common Misconceptions
- **"A strategy is a roadmap."** A roadmap is the action list; without diagnosis and guiding policy, teams cannot make consistent decisions you did not foresee.
- **"Long docs show rigor."** Executives and partner teams read the first page. Put the north star and asks up front; details go in appendices.
- **"Committing to everything shows ambition."** Labeling uncertain work as committed burns trust when it slips. Call bets bets, with kill criteria.
- **"Once approved, the job is done."** Adoption, planning-cycle integration and periodic re-scoring are most of the work.
- **"Principals write strategy alone."** The best docs are co-authored with the senior engineers and managers who will execute them; that is how they get adopted.

## Socratic Check
1. Your vision doc has five principles, and every partner team agreed with all of them immediately. What might that tell you?
<details><summary>Answer</summary>
The principles may not rule anything out. A good principle constrains a plausible choice someone would otherwise make ("no region-specific code paths" stops a team shipping a quick per-region fix). If nobody objected, test each principle by asking "what decision would this change?" If none, it is a platitude and should be sharpened or removed.
</details>

2. Halfway through year one, Bet A's indicator shows contention incidents down only 10% for migrated tenants. What do you do?
<details><summary>Answer</summary>
Apply the pre-agreed criterion rather than rationalizing. Investigate whether the hypothesis was wrong (contention comes from a shared dependency the cell does not isolate) or the measurement was premature. Then pivot or stop the bet, publish the update to sponsors and partners with the data, and redirect staffing. Doing this openly builds more credibility than pressing on quietly.
</details>

---

## Quick Summary
- Strategy = diagnosis + guiding policy + coherent actions, not a goal list.
- Vision docs need data-backed diagnosis, a short north star, principles that say no, and explicit non-goals.
- Roadmaps use horizons; uncertain items are bets with indicators and kill criteria.
- Adoption comes from pre-socializing, a sponsor and getting into planning and headcount.
- Re-score and republish on a cadence.

## Next Steps
- Practise: `/learn:practice Multi-Year Technical Strategy`
- Quiz: `/learn:quiz Multi-Year Technical Strategy`
