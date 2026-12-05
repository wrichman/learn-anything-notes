# Build, CI & Engineering Systems — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~45 min

## Scenario
Your team's PR validation pipeline has been "randomly red" for two weeks. People have started re-queuing builds until they pass, and yesterday a real billing regression was merged because everyone assumed its failure was "just flakiness". Your lead asks you to sort out what's flaky versus genuinely broken and propose a process so it doesn't happen again. A related feature you own also needs to ship next week through the team's ring-based deployment.

Open `starter.py` and run `python3 starter.py`.

## Your task
- [ ] **TODO 1-3:** Implement `pass_rate`, `flaky_tests` and `consistently_failing` so the checks pass.
- [ ] **TODO 4:** Explain why `test_processes_expired_holds` is flaky and rewrite it deterministically (pseudo-code is fine).
- [ ] Write a short team-channel post (5-8 lines): which tests are flaky, which failure is real, what you're doing about each (bugs, owners, quarantine), and the rule going forward on retries.
- [ ] Sketch a pipeline change (YAML or bullets) that runs quarantined tests in a non-blocking lane while keeping them visible.
- [ ] List the rollout steps for your feature: flag default, ring order, what health signal gates each step, and how you'd roll back.

## Hints
<details><summary>Hint 1</summary>Flaky means "different outcomes on the same commit". A test that fails on every run of one commit, but passed before, is a regression introduced by that commit, not flakiness.</details>
<details><summary>Hint 2</summary>The flaky test depends on wall-clock time and agent speed. Inject a clock (or make expiry a function of a passed-in "now") and advance it explicitly instead of sleeping.</details>

## What good looks like
- Flakiness is defined by same-commit evidence, and the real regression is called out as such.
- Every quarantined test has an owner, a linked bug and a target date; nothing is silently disabled.
- The rewritten test is deterministic and still tests the behaviour.
- The channel post is short, factual, and sets a clear norm (e.g. "a red build gets investigated before retry").
- Rollout uses flags and rings with bake time and explicit health gates, plus a concrete rollback path.

## When you're done
Run `/learn:practice Build, CI & Engineering Systems` in Claude Code and paste or point to your answer for feedback.
