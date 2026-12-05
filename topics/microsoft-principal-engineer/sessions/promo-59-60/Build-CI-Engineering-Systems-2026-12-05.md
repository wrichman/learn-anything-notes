# Build, CI & Engineering Systems — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 59 → 60: Reliable Contributor → Build, CI & Engineering Systems
> **Level:** intermediate

---

## Positioning
A reliable contributor understands how code gets from their branch to production: the build, the PR validation pipeline, and the safe deployment process. At 59 → 60 you are expected to unblock yourself when the pipeline fails, not to treat it as a black box, and to leave it no worse (ideally better) than you found it.

## Core Mechanism

### Build pipelines
Microsoft teams typically use Azure Pipelines (Azure DevOps) or GitHub Actions, often with internal templates layered on top that inject compliance steps (code signing, credential scanning, static analysis, SBOM generation).

- **Stages:** restore dependencies → compile → unit tests → static analysis/security scans → package artifacts → (later) deploy. Integration tests may run in a separate stage against emulators or a test environment.
- **PR validation vs official builds.** A PR build runs on every push to a PR and is usually required by branch policy before merge. An official/CI build runs after merge on `main`, produces signed, versioned artifacts, and is what gets deployed. "Works in my PR build" does not guarantee the official build passes (different configuration, signing, extra tests).
- **Reproducibility.** Pin dependency versions (lock files, central package management), use internal package feeds rather than pulling directly from the public internet, and make builds deterministic so the same commit produces the same artifact.
- **Read the logs top-down.** The first error is usually the real one; later errors cascade. Know how to rerun a single failed job, download artifacts, and reproduce the step locally with the same command.
- **Speed matters.** Caching, incremental and distributed builds, and test sharding keep PR feedback in minutes. Slow pipelines push engineers toward big batched PRs.

### Flaky tests
A flaky test passes and fails on the same code. It erodes trust: people start re-running until green and ignoring real failures.

- **Common causes:** timing/sleeps and race conditions, shared state or test-order dependence, real network/clock/time zones, unseeded randomness, resource limits on build agents, dependence on external services.
- **Detect:** rerun history, pass rate per test across many runs (many pipelines show a test analytics view), "failed then passed on retry" signals.
- **Respond:** don't just hit retry. File a bug owned by the test's owner, quarantine (disable or move to a non-blocking lane) with a linked bug and a deadline, then fix the root cause: inject clocks, isolate state, await conditions instead of sleeping, replace external calls with fakes.
- **Never quarantine silently** or leave tests disabled indefinitely; untested code paths are where incidents come from.

### Branching and deployment
- **Trunk-based development** is the common pattern: short-lived feature branches merged into `main` via PR, with branch policies (required reviewers, green build, linked work item, comment resolution). Long-lived feature branches cause painful merges.
- **Release branches** may be cut for products with versioned releases or servicing (hotfix by cherry-pick from `main`).
- **Separate deploy from release.** Code deploys dark behind feature flags; the flag turns the behaviour on gradually.
- **Safe deployment practices** at Azure scale: progressive exposure through rings/stages (e.g. test → canary → a pilot region → broader waves), with bake time and health checks (error rates, latency, crash counts) gating each step and automatic or quick rollback. Never deploy everywhere at once; configuration changes deserve the same rollout discipline as code.
- **Rollback readiness:** before you merge, know how your change is turned off: flag flip, revert PR, or redeploy the previous build.

## Analogy
CI/CD is an airport: the build is check-in and security (every bag scanned the same way), PR validation is the gate check, and safe deployment is letting a few passengers board each section before the whole plane, while watching that nothing goes wrong. A flaky test is a metal detector that beeps at random: soon everyone ignores it, which is worse than not having one.

What it does NOT cover: airports don't let you undo a flight. Software rollback and feature flags give you that option, and designing for it is part of the job.

## Worked Example
Your PR build fails in `OrderServiceTests.ProcessesExpiredHolds` but passed on retry. Your change didn't touch that code.

1. Check test history: pass rate 94% over the last 200 runs on `main`, failures on several unrelated PRs. It's flaky, not you.
2. Read the test: it creates a hold expiring in 100 ms and calls `Thread.Sleep(150)`. On a busy agent, processing can lag.
3. Action: file a bug assigned to the owning team (or yourself if it's your team), quarantine with a linked bug ID, and post in the team channel. Then fix it: inject a fake clock and advance time instead of sleeping.

Pipeline excerpt showing a separate non-blocking quarantine lane:

```yaml
stages:
- stage: Build
  jobs:
  - job: BuildAndTest
    steps:
    - script: dotnet build --configuration Release
    - script: dotnet test --filter "Category!=Quarantined" --logger trx
      displayName: Unit tests (blocking)
    - script: dotnet test --filter "Category=Quarantined" --logger trx
      displayName: Quarantined tests (non-blocking, tracked by bug)
      continueOnError: true
```

## Common Misconceptions
- "If retry makes it green, it's fine." Retrying hides real race conditions that may also exist in production code.
- "CI is the build team's job." You own the health of the tests and pipeline steps your code touches.
- "Trunk-based means pushing straight to main." It means small, frequent merges through PR validation and policies.
- "Merged means released." With flags and rings, merge, deploy and exposure are separate, deliberate steps.
- "Config changes are safe to push everywhere." Many large outages start with global configuration changes; they need progressive rollout too.

## Socratic Check
1. Why do safe deployment practices insist on bake time between rings, even when the canary looks healthy after five minutes?
<details><summary>Answer</summary>Many failures are slow or load-dependent: memory leaks, daily traffic peaks, certificate or cache expiry, rare code paths. Bake time lets health signals accumulate before blast radius increases.</details>

2. A test fails 1 in 30 runs. Name two plausible causes and the fix for each.
<details><summary>Answer</summary>Fixed sleep/timing race → wait on a condition or inject a fake clock. Shared state/test-order dependence → isolate setup and teardown per test. (Also: unseeded randomness → seed or fix inputs; external service → replace with a fake.)</details>

---

## Quick Summary
- Know your pipeline stages and the difference between PR validation and official builds; read logs from the first error.
- Treat flaky tests as bugs: detect, quarantine with an owner, fix the root cause.
- Trunk-based development with short-lived branches and branch policies; feature flags separate deploy from release.
- Ship through rings with bake time, health gates and a rollback plan.

## Next Steps
- Practise: `/learn:practice Build, CI & Engineering Systems`
- Quiz: `/learn:quiz Build, CI & Engineering Systems`
