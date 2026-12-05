# Estimating & Unblocking Small Tasks — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 59 → 60: Reliable Contributor → Estimating & Unblocking Small Tasks
> **Level:** intermediate

---

## Positioning
"Reliable" at 59 → 60 largely means predictable: you say roughly how long something will take, you surface risks early, and you don't stay silently stuck for days. Managers typically weigh this heavily, because it determines whether they can plan around you.

## Core Mechanism

### Breaking down work
- **Clarify "done" first.** Before estimating, write the acceptance criteria: behaviour, tests, docs, telemetry, deployment/flag state. Many overruns come from a different idea of done (e.g. "code merged" vs "enabled in production").
- **Decompose to tasks of about half a day to two days.** Smaller tasks are easier to estimate, review (one PR each) and track on the sprint board. If you can't describe the first concrete step, the task isn't understood yet.
- **Include the invisible work:** understanding the code, writing tests, review rounds, CI time, deployment through rings, updating docs/runbooks, coordinating with another team's API.
- **Spike the unknowns.** If a piece is genuinely uncertain ("does the storage SDK support conditional batch writes?"), timebox a spike (e.g. half a day) whose output is an answer and a revised estimate, not production code.
- **Estimate in ranges and state assumptions.** "2-3 days, assuming the existing retry helper works for queues; if not, add 2 days." Compare with how long similar past tasks actually took; most engineers underestimate by a consistent factor.
- **Re-estimate when you learn.** An estimate is a forecast, not a promise. When new information arrives, update the work item and tell the person depending on it the same day.

### Asking for help early
- **Timebox being stuck.** A common heuristic: if you've made no real progress for about an hour or two on a known problem (sooner for environment/access issues that someone else can resolve in minutes), ask. Waiting days to look self-sufficient is the expensive mistake.
- **Ask a good question.** Context (what you're trying to do and why), what you tried, what you observed (error, logs, link to build), your current hypothesis, and the specific ask. This respects the helper's time and often solves the problem as you write it.
- **Ask in the right place.** Team channel or the area owner for code questions; partner team's support channel or on-call alias for their service; your lead/manager for priority conflicts. Public channels help the next person too.
- **Escalate blockers, not just questions.** If you're waiting on another team, access approval or a decision, say so in stand-up and on the work item with what you need, from whom and by when. Your lead can only unblock what they know about.
- **Close the loop:** thank the helper, document the answer (wiki, code comment, onboarding notes).

### Status that builds trust
Short, factual updates: done / next / blocked / risk to the date. Raising a slip early ("this will be Thursday, not Tuesday, because X") is seen as reliability; raising it on the due date is not.

## Analogy
Estimating is like a GPS arrival time: it starts from a plan, updates continuously as traffic appears, and is useful precisely because it tells you early when you'll be late. Asking for help is like calling ahead when you're lost instead of driving in circles for an hour.

What it does NOT cover: GPS has historical traffic data for every road. For novel work you have none, which is why spikes and ranges matter.

## Worked Example
Work item: *"Add retry with exponential backoff to the blob upload path."* Breakdown posted on the work item:

| # | Task | Estimate | Notes |
|---|------|----------|-------|
| 1 | Read upload path, find existing retry helpers | 0.5 d | Does `RetryPolicy` already exist? |
| 2 | Implement backoff with jitter + unit tests (fake clock) | 1 d | |
| 3 | Add telemetry: retry count, final outcome | 0.5 d | |
| 4 | PR review + CI | 0.5-1 d | Reviewer availability |
| 5 | Roll out behind flag through test ring and canary | 1 d elapsed | Bake time |
| | **Total** | **3.5-4 d** | Assumes SDK exposes retryable error codes |

Day 2, the SDK wraps all failures in one generic exception. After about 90 minutes of trying, you post:

> *"Working on #4567 (upload retries). I need to distinguish throttling (503/429) from auth failures. The storage SDK wrapper throws `StorageOperationException` with no status code (stack + build link here). I tried inspecting `InnerException` (null) and SDK docs. Hypothesis: our wrapper drops the response. @area-owner, is there a supported way to get the status code, or should I extend the wrapper? This adds ~1 day to my estimate if I extend it; updated the work item."*

## Common Misconceptions
- "A good engineer never needs help." Seniors ask often; they just ask well and early.
- "Padding every estimate is safe." Hidden padding destroys trust; explicit ranges and assumptions build it.
- "An estimate is a commitment." It's a forecast; the commitment is to tell people promptly when it changes.
- "Breaking down work is the manager's job." At 60 you're expected to decompose your own tasks and surface dependencies.
- "Being blocked by another team means waiting." You escalate with a specific ask and work on something else meanwhile.

## Socratic Check
1. Your 2-day task is at day 3 and you're about 60% done. What do you communicate, to whom, and when?
<details><summary>Answer</summary>Today, to whoever depends on it (lead, partner, stand-up): what's done, what's left, why it took longer (the specific surprise), the new range, and whether you need help. Update the work item too.</details>

2. What makes "it's not working, can you help?" a poor question, and how do you fix it?
<details><summary>Answer</summary>It has no context, evidence or specific ask, so the helper must interrogate you. Add goal, what you tried, exact error/logs/links, your hypothesis, and a concrete question.</details>

---

## Quick Summary
- Define done, then decompose into half-day to two-day tasks, including invisible work.
- Estimate in ranges with assumptions; spike unknowns; re-estimate as you learn.
- Timebox being stuck and ask well: context, tried, observed, hypothesis, ask.
- Surface slips and blockers early with a specific ask; close the loop.

## Next Steps
- Practise: `/learn:practice Estimating & Unblocking Small Tasks`
- Quiz: `/learn:quiz Estimating & Unblocking Small Tasks`
