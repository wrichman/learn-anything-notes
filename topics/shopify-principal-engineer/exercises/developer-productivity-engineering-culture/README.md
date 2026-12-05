# Developer Productivity & Engineering Culture — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
You are the principal developer responsible for developer experience on a large Rails modular monolith deployed continuously. A developer survey ranks "CI is slow and unreliable" as the top complaint. Data you have:
- About 2,500 CI runs per day. Push-to-result is p50 22 minutes, p90 41 minutes.
- Tests run on 40 parallel shards split by file count; the slowest shard takes 3x the fastest.
- Each shard spends 5 minutes on setup (dependency install and database preparation), with no caching.
- About 300 tests have a measurable flake rate averaging 0.1% each.
- A team lead proposes "auto-retry every failed test up to three times" as the fix.
- Separately, about a third of teams have stopped using the standard component template because it still targets an older framework version.

## Your task
- [ ] Open `starter.py` and implement `shard_wall_time`, `spurious_red_rate` and `waiting_hours_per_day` so the self-checks pass (`python3 starter.py`).
- [ ] Use the functions to estimate the current spurious red rate and how much wall time duration-based sharding and cached setup could save.
- [ ] Write a response to the auto-retry proposal: what it gets right, what it hides, and what you propose instead.
- [ ] Write a one-page plan with baseline metrics, three to five changes, a target for each, and how you will report progress.
- [ ] Propose how to bring the component template back into use without a mandate, and one change to how the organization recognizes quality work.

## Hints
<details><summary>Hint 1</summary>Longest-processing-time-first assignment (sort tests by duration descending, always give the next test to the least-loaded shard) is a simple, good balancing heuristic.</details>
<details><summary>Hint 2</summary>Probability at least one of n independent tests fails spuriously is 1 - (1 - p)^n.</details>

## What good looks like
- Metrics separate p50 and p90, queue time and spurious reds.
- Sharding, caching and test selection are prioritized before deleting tests.
- Auto-retry is not rejected outright: maybe a single retry with flake reporting, but quarantine with owners and fixing root causes is the real plan.
- Impact estimates are labelled as upper bounds and tied to measurable targets.
- The paved-road fix updates the template and offers migration tooling; recognition rewards simplification and reliability work.

## When you're done
Run `/learn:practice Developer Productivity & Engineering Culture` in Claude Code and paste or point to your answer for feedback.
