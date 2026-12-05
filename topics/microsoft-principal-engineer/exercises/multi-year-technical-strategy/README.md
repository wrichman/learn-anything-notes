# Multi-Year Technical Strategy — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~60 min

## Scenario
You are a senior engineer (level 64) on a team that owns an internal telemetry ingestion pipeline. About 25 product teams send logs and metrics through it. Over the past year:
- Ingestion volume has roughly tripled and is forecast to keep growing fast.
- Cost of goods sold for the pipeline is now one of the largest line items in your org's budget review.
- Roughly a third of your Sev2 incidents involve a single hot partition in the ingestion tier.
- Two partner teams have built their own side pipelines because yours could not meet their latency needs.
- Your Partner-level leader has asked for "a plan for where this pipeline needs to be in three years" before next semester planning.

## Your task
- [ ] Write a one-paragraph **diagnosis** that names the two or three forces that matter most and the data you would cite (say which telemetry, ICM or cost sources).
- [ ] Write a **north star** (at most 5 sentences) and **3-4 principles**, each of which rules out a plausible alternative. Add at least two **non-goals**.
- [ ] Draft a **Now / Next / Later** roadmap with owners or owning teams for the "Now" items.
- [ ] Define **two bets**, each with a hypothesis, cost envelope, leading indicator, check date and kill criterion.
- [ ] List the **people you would pre-socialize with** before the formal review, and what you need from each.

## Hints
<details><summary>Hint 1</summary>The side pipelines are a signal, not only a nuisance. Your diagnosis should ask why they exist and whether your strategy embraces, absorbs or explicitly does not serve those needs.</details>
<details><summary>Hint 2</summary>Test each principle with "what decision would this change next quarter?" If you cannot name one, it is a platitude.</details>

## What good looks like
- Diagnosis is grounded in specific, checkable data sources rather than adjectives.
- Principles and non-goals clearly exclude real options (e.g. "no per-tenant custom schemas in the hot path").
- "Now" items are small enough to staff this semester and deliver standalone value.
- Bets have kill criteria decided up front and indicators measurable within one or two semesters.
- Pre-socialization list includes partner teams whose roadmaps change, the cost/finance owner, and the sponsor.
- The whole thing could be read by a CVP-level reader in under five minutes for the top page.

## When you're done
Run `/learn:practice Multi-Year Technical Strategy` in Claude Code and paste or point to your answer for feedback.
