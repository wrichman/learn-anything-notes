# Interviewing & Raising the Bar — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
You are on a five-person loop for an L6 backend engineer. Your slot is assigned "Dive Deep" and "Have Backbone; Disagree and Commit", plus 15 minutes of system design. Your raw interview notes include:

- Story 1 (Dive Deep): "We had latency issues in our checkout service, so we profiled it and found it was the database. We added caching and latency went way down." When asked for numbers: "I think p99 went from around a second to something much lower." When asked who found the root cause: "The team did a deep dive together."
- Story 2 (Disagree and Commit): Pushed back on a manager's plan to skip load testing before a launch, wrote a one-page doc with the previous year's peak data, lost the argument, then personally built a lightweight load test over a weekend that found a connection-pool limit before launch.
- System design: Designed a rate limiter. Chose a token bucket per client, stored in a shared cache, discussed what happens when the cache is unavailable (fail open with a local fallback limit). Did not discuss multi-region until asked.

The hiring manager has told the loop the team is "desperate" and the role has been open five months.

## Your task
- [ ] Write the follow-up questions you should have asked during Story 1 (at least four), and what an L6-level answer would contain.
- [ ] Write your complete feedback as you would submit it: vote, level, per-competency evidence, strengths, concerns, and what you did not get signal on.
- [ ] Separate one observation from one inference in your notes and show how you would phrase each.
- [ ] Write the two or three sentences you would say in the debrief if the hiring manager argues the team's urgency justifies a borderline hire.
- [ ] Propose one improvement to your own question for "Dive Deep" so it yields better signal next time.

## Hints
<details><summary>Hint 1</summary>Story 1 has no individual contribution, no specific metric and no mechanism for the root cause. Probe for "what did the profile show", "what was the cache hit rate and invalidation strategy", "what did you personally do".</details>
<details><summary>Hint 2</summary>Mixed evidence is normal. Your job is not to decide alone but to make the evidence and its weight clear so the debrief can decide.</details>

## What good looks like
- Follow-ups target specifics, individual actions, data and second-order effects (cache invalidation, consistency, what broke later).
- Feedback leads with a clear vote and level, uses evidence instead of adjectives, and names gaps in signal.
- Story 2 is credited as strong evidence for Disagree and Commit, with the specific actions cited.
- The Dive Deep concern is stated precisely and its weight explained relative to the L6 bar.
- Debrief statement addresses urgency without dismissing it, and keeps the decision on evidence.

## When you're done
Run `/learn:practice Interviewing & Raising the Bar` in Claude Code and paste or point to your answer for feedback.
