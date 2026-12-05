# Developer Productivity & Engineering Culture — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L8 → L9: Principal Developer, Company-Wide Leverage → Developer Productivity & Engineering Culture
> **Level:** advanced

---

## Positioning
At L8 you improve how a group of teams builds and ships. At L9 you are accountable for the leverage of the whole engineering organization: every minute you take off CI, every sharp edge you remove from the default way of building, is multiplied by thousands of developers and tens of thousands of deploys. In a large Rails monolith with continuous deployment, the feedback loop *is* the product you ship to developers. The skill is treating productivity as an engineering problem with measurements, while shaping a culture where craft and quality are the easy default rather than a heroic exception.

## Core Mechanism

### 1. CI and test speed
- **Measure the loop developers feel.** Time from push to a trustworthy CI result (p50 and p90), time from merge to production, queue time waiting for runners, and the rate of red builds that were not caused by the change (flakes, infrastructure). Averages hide the pain; developers remember the p90.
- **Wall time is set by the critical path.** A large test suite is split across many parallel workers; wall time is roughly the slowest shard plus setup. Balancing shards by historical duration (not file count) and cutting fixed setup (boot, database preparation, dependency install via caching) often matters more than speeding individual tests.
- **Run less, safely.** Test selection based on what changed (dependency graphs between components, which a modular monolith with enforced boundaries makes more reliable) can skip unaffected tests, with a full run on the main branch or before deploy as a backstop.
- **Flaky tests are a tax on trust.** If each of 200 slightly flaky tests fails 0.1% of the time, a build is spuriously red about 18% of the time (1 - 0.999^200). Developers learn to retry blindly, and real failures slip through. Track flake rate per test, quarantine with an owner and deadline, and fix root causes (time, ordering, shared state, network).
- **Fast tests by design.** Prefer unit tests without database or network for logic; keep a smaller set of integration and system tests for critical flows. Test pyramids are a cost model, not a rule.

### 2. Paved roads
- **A paved road is the supported default path** for a common job: creating a component, adding a background job, exposing an API field, adding a flag, deploying a service. It bundles templates, libraries, CI configuration, observability and documentation, so the easy way is also the safe way.
- **Paved, not mandated.** Teams can go off-road when they have a real reason, but they own the extra cost. Most adoption should come from the road being better, not from policy.
- **Encode guardrails in tools, not wikis.** Dependency checks between components (the publicly described packwerk approach), linters, static analysis, generated boilerplate and pre-configured dashboards enforce standards at the moment of work.
- **Treat it as a product.** Internal developers are the customers: interview them, measure adoption and satisfaction, publish a roadmap, and deprecate old paths with migration tooling.
- **Keep the road maintained.** A paved road that lags behind the framework or language version becomes the reason teams leave it. Upgrades of shared dependencies (Ruby, Rails, core gems) are a platform responsibility, ideally done continuously rather than in multi-year jumps.

### 3. Craft and quality
- **Culture is what is rewarded and what is easy.** If promotions celebrate launches but not deleted code, quieter quality work disappears. Recognize simplification, migrations finished, and incidents prevented.
- **Quality bars made explicit.** Code review norms, definition of done (tests, observability, rollout plan), and clear ownership of every component reduce argument and variance.
- **Leaders model it.** A principal who writes small, well-tested pull requests, deletes dead code and runs a clear incident review sets the norm more effectively than a memo.
- **Measure carefully.** Frameworks such as DORA (deployment frequency, lead time, change failure rate, time to restore) and SPACE (satisfaction, performance, activity, communication, efficiency) help, but individual-level activity metrics (lines of code, PR counts) distort behaviour. Use system-level metrics plus regular developer surveys.

### Productivity checklist
CI p50/p90 and queue time tracked; flake rate per test with quarantine owners; shard balancing by duration and setup cached; change-based test selection with full-run backstop; paved roads for the top five developer tasks with adoption metrics; guardrails in tools; dependency upgrades scheduled continuously; system-level metrics plus surveys, no individual activity ranking.

## Analogy
Developer productivity work is like running a city's road network. Paved roads are the well-signed highways that most traffic should use; dirt roads are allowed but slower. CI is the toll booth everyone passes through: shaving ten seconds there helps every driver every day. Flaky tests are traffic lights that turn red at random; drivers soon start running them.

What it does NOT cover: roads do not change their own behaviour, but developers adapt to the system you build, sometimes by gaming metrics. Culture and incentives have no simple asphalt equivalent.

## Worked Example
A principal developer is asked why "CI got slow" in the main monolith.

```text
Baseline (last 30 days)
  push -> CI result     p50 18 min   p90 34 min
  runner queue time     p50 1 min    p90 9 min    (peaks at 10:00-12:00 UTC and 15:00-17:00 UTC)
  spurious red builds   14% of runs   (top 25 tests explain 80% of flakes)
  slowest shard / fastest shard = 2.6x   (shards split by file count)
  per-shard setup       4.5 min (DB setup + gem install, not cached)

Plan (each item measurable)
  1 Balance shards by recorded test duration          target slowest/fastest < 1.2x
  2 Cache dependencies, snapshot DB schema            target setup < 1.5 min
  3 Quarantine top 25 flaky tests with owners, 2-week fix SLA; fail build on new flakes
  4 Autoscale runners on queue depth                  target queue p90 < 2 min
  5 Pilot change-based test selection for 3 components; full suite on main as backstop

Expected impact
  p50 18 -> ~10 min; p90 34 -> ~15 min; spurious red 14% -> < 3%
  ~3,000 CI runs/day x ~8 min saved ~= 400 developer-hours of waiting per day
  (not all waiting is lost time, so report it as an upper bound)
```

The diagnosis comes from data, each change has a target, and the impact estimate is honest about its limits.

## Common Misconceptions
- "Make tests faster by deleting slow ones." Coverage of critical flows matters; first fix sharding, setup and selection.
- "Retrying flaky tests automatically solves flakiness." Auto-retry hides real intermittent bugs and erodes trust; track and fix flakes.
- "Paved roads mean mandates." Mandates create resentment and workarounds; a better default earns adoption.
- "Measure productivity by PRs or lines per developer." Individual activity metrics are easy to game and punish valuable work like review and mentoring.
- "Culture can't be engineered." Incentives, defaults, tooling and leaders' visible behaviour shape culture directly.

## Socratic Check
1. A suite has 400 tests that each flake independently at 0.05%. Roughly what share of builds is spuriously red, and what does that do to developer behaviour?
<details><summary>Answer</summary>1 - 0.9995^400 is about 18%. Nearly one in five builds is red without cause, so developers start retrying blindly and ignoring failures, which lets real regressions through. The fix is tracking flake rate per test, quarantining with owners, and fixing root causes.</details>

2. Several teams avoid the standard background-job template and build their own. What questions do you ask before deciding whether to mandate the paved road?
<details><summary>Answer</summary>Why they left: is the road missing a capability, too slow, poorly documented, or outdated? Is their need common? What does the divergence cost (on-call, security, observability gaps)? Usually the right move is to improve the road with their requirements and add migration tooling; mandate only where divergence creates real risk, such as security or data integrity.</details>

---

## Quick Summary
- CI feedback time and trust are leverage multiplied by every developer; measure p50/p90, queue time and spurious reds.
- Balance shards by duration, cache setup, and select tests by change with a full-run backstop.
- Flakes compound: many slightly flaky tests make many red builds; quarantine and fix.
- Paved roads make the safe path the easy path; run them as products with guardrails in tools.
- Craft and quality follow incentives, defaults and visible leadership; use system-level metrics, not individual activity counts.

## Next Steps
- Practise: `/learn:practice Developer Productivity & Engineering Culture`
- Quiz: `/learn:quiz Developer Productivity & Engineering Culture`
