# Communicating with Leadership — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Scenario · **Time:** ~45 min

## Scenario
You are a principal developer. Over the past quarter you have found that the merchant admin's product search depends on an aging search cluster that is two major versions behind, near storage capacity, and has had three partial outages this year (each about 40 minutes of degraded search for a subset of shops). A team-level effort to upgrade in place has stalled twice. You see three options:
- **A:** Continue as is, add storage, and accept outage risk.
- **B:** Upgrade in place with a dedicated team of four for one quarter; feature work on search filters slips.
- **C:** Migrate to a managed search service; six to eight developers for two quarters, with a recurring cost increase and data-residency questions to resolve.

Peak season is in ten weeks. You have 10 minutes in the next engineering leadership review, and the CTO prefers a one-page pre-read circulated 48 hours ahead. Your draft pre-read currently starts with a page of architecture diagrams.

## Your task
- [ ] Write the one-page pre-read: ask and recommendation in the first two lines; situation, complication, resolution; an options table on the same dimensions; a risk table; confidence levels; what happens if no decision is made.
- [ ] Translate at least three technical facts into merchant or business impact.
- [ ] Plan the 10 minutes: what you say in the first 60 seconds, and when you stop to take questions.
- [ ] Write crisp (two to three sentence) answers to: "Why now?", "What's the smallest version?", and "Why not just do C and be done?"
- [ ] Draft the follow-up message recording the decision and next steps.

## Hints
<details><summary>Hint 1</summary>Peak season and the three outages are your "why now". Consider whether part of B (for example, capacity and failover hardening) can land before code freeze while the larger decision waits.</details>
<details><summary>Hint 2</summary>Option C may be the right long-term answer and still the wrong one to start ten weeks before peak. Separating "what before peak" from "what after" can make the decision easier.</details>

## What good looks like
- First two lines contain the ask, the recommendation and the deadline.
- Merchant impact (degraded search during peak, admin slowness) and business cost are quantified with ranges.
- Options are real, including do nothing, compared on the same columns, with reversibility noted.
- Risks have likelihood, impact, early detection and mitigation; confidence is explicit.
- Architecture detail moved to an appendix.
- Answers are direct first, then context; follow-up message records decision, owner and dates.

## When you're done
Run `/learn:practice Communicating with Leadership` in Claude Code and paste or point to your answer for feedback.
