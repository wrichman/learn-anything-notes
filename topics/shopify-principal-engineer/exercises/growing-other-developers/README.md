# Growing Other Developers — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
You are the staff developer on a seven-person team that owns inventory reservations. Two people have asked for your help growing:

- **Developer A** (mid-level, 18 months on the team): ships reliable features, rarely speaks in design reviews, has never written an RFC. Says they want to "get to Senior".
- **Developer B** (Senior, new to the company, 3 months): strong technically, tends to rewrite others' PRs in review comments, and has asked to "lead something bigger".

Upcoming work over the next quarter:
1. Make reservation expiry an idempotent, resumable background job (current version occasionally double-releases stock).
2. Write an RFC on whether to split reservation reads from writes before peak season.
3. Coordinate with the checkout team to adopt a new reservation API (two other teams involved).
4. Run the team's first load test of reservations at 2x last peak.

You currently do most of the design work and review almost every PR in this area.

## Your task
- [ ] Match each developer to one or two stretch assignments from the list and justify the fit against their goals.
- [ ] For each assignment write a one-paragraph delegation brief: outcome owned, support rung and when it changes, decision points, escalation guardrails, check-in cadence, and who gets visibility.
- [ ] Write the first mentoring conversation plan for Developer A: three coaching questions, one piece of specific feedback (situation-behaviour-impact), and what you will sponsor them for.
- [ ] Write the feedback you will give Developer B about their review style, framed as growth toward staff-level influence.
- [ ] Define how you will know, at the end of the quarter, that this worked (for them and for your own load).

## Hints
<details><summary>Hint 1</summary>The RFC and cross-team coordination are visibility-heavy and build influence; the idempotent job and load test build technical depth and are more recoverable.</details>
<details><summary>Hint 2</summary>Developer B's review habit is a growth opportunity: leading others means enabling their solutions, not replacing them. Consider pairing them as a reviewer/mentor for someone else.</details>

## What good looks like
- Assignments are at the edge of each person's ability, matter to the team, and are recoverable.
- Briefs delegate outcomes, not task lists, and state the support rung explicitly.
- Guardrails cover merchant-facing risk and the pre-peak freeze.
- Feedback is specific and behavioural, not about personality.
- Success measures include the developers' independent behaviour and a reduction in your own review and design bottleneck.

## When you're done
Run `/learn:practice Growing Other Developers` in Claude Code and paste or point to your answer for feedback.
