# Navigating & Debugging a Large Codebase — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 59 → 60: Reliable Contributor → Navigating & Debugging a Large Codebase
> **Level:** intermediate

---

## Positioning
This is the first skill a new SDE (level 59) is judged on: can you find your way around a multi-million-line repo and fix a real bug without someone walking you through it? Promotion to 60 typically expects that you close bugs and small features in your team's area independently, which is impossible without a repeatable method for reading code and reproducing problems.

## Core Mechanism

### Reading unfamiliar code: go top-down, then follow one thread
Large Microsoft codebases (an Azure resource provider, an Office service, a Windows component) are too big to "read". You navigate them with questions, not page-by-page.

1. **Orient from the outside in.** Read the README/onboarding wiki, the folder layout, the build definitions (`*.csproj`, `dirs.proj`, `package.json`, pipeline YAML) and the service's entry points (controllers, `Program.cs`/`Startup`, queue handlers, timer jobs). The build graph tells you what is shipped and what depends on what.
2. **Pick one request and trace it end to end.** Choose a concrete API call or user action and follow it: entry point → validation → business logic → storage/downstream call → response. Note the 5-10 types that matter. Ignore everything else for now.
3. **Use tools, not scrolling.** "Go to Definition", "Find All References", call hierarchy, and repo-wide code search (e.g. Azure DevOps/GitHub code search, `git grep`, ripgrep). Search for distinctive strings: error messages, log event names, config keys, feature-flag names, HTTP routes. An error string in a customer ticket is often the fastest way into the code.
4. **Read the tests.** Unit and integration tests are executable documentation of intended behaviour and show how to construct the objects you care about.
5. **Read history.** `git log -p`/`git blame` on the suspicious lines, plus the linked PR and work item, tell you *why* the code looks odd. Many "obvious bugs" are deliberate workarounds.
6. **Write it down.** Keep a scratch map: entry point, key classes, data flow, open questions. Turn it into a wiki page or onboarding note later; that is visible contribution.

### Debuggers, logs and repro steps
Debugging is the scientific method applied to code: observe, hypothesise, test, narrow.

- **Get a reliable repro first.** Write down exact steps, inputs, build/version, environment (dev box, test ring, region) and expected vs actual result. A bug you cannot reproduce is a bug you cannot prove fixed. If it only happens in production, the repro becomes "a query that finds affected requests".
- **Shrink the repro.** Remove inputs and steps until it still fails. Best outcome: a failing unit test that encodes the bug.
- **Use the debugger deliberately.** Breakpoints at the boundary where data is last known-good and first known-bad; conditional breakpoints for one tenant/ID; watch windows; "break on exception thrown" for swallowed exceptions; step into only when you have a reason. For crashes, a memory dump (WinDbg, dotnet-dump, Visual Studio) shows the stack and state at failure.
- **Use logs and telemetry for what you cannot attach to.** Production services emit structured logs and traces (often queried with KQL in tools like Azure Data Explorer/Kusto or Application Insights). Filter by correlation/activity ID to see one request across services; compare a failing and a succeeding request side by side.
- **Bisect.** If it worked before, find the change that broke it: `git bisect` across commits, or compare build versions/deployment rings in telemetry ("started after build X reached ring 1").
- **Fix the cause, not the symptom,** then add a regression test and, where it was hard to find, a better log line or error message for the next person.

### Behaviours reviewers notice at this level
- You timebox exploration and ask a targeted question when stuck ("I traced X to Y; is Z expected?").
- Your bug notes include repro, root cause, fix and test, so anyone can follow them.

## Analogy
Navigating a large codebase is like learning a new city with a map app: you do not walk every street; you learn the main roads (entry points, build graph), then follow a single route (one request trace) and use search for addresses (code search on error strings). Debugging is a detective re-enacting the crime: first make it happen again on demand, then narrow down suspects.

What it does NOT cover: a city does not change underneath you every day. Codebases do, so history (`git blame`, PRs) and ownership matter in a way the map analogy misses.

## Worked Example
A customer ticket reports intermittent `409 Conflict` errors when updating a resource tag. You are new to the resource provider.

1. Code search for the error message text `"ETag mismatch"` lands in `ResourceUpdateHandler.cs`.
2. Find All References shows two callers: the PUT path and a background reconciliation job.
3. Telemetry query to compare failing requests:

```kusto
ServiceRequests
| where TIMESTAMP > ago(1d) and OperationName == "PutResourceTags"
| summarize total = count(), conflicts = countif(HttpStatus == 409) by bin(TIMESTAMP, 1h), BuildVersion
| extend conflictRate = round(100.0 * conflicts / total, 2)
| order by TIMESTAMP asc
```

The conflict rate jumps from ~0.1% to ~4% only on the newest `BuildVersion`.
4. `git log` between the two builds shows a PR that shortened the reconciliation job interval. Hypothesis: the job writes the resource between the client's GET and PUT, changing the ETag.
5. Repro: a unit test that runs a reconciliation write between read and update fails with 409. Fix: the job should skip no-op writes (it was rewriting identical data and bumping the ETag). Test now passes; PR description includes the query, root cause and test.

## Common Misconceptions
- "I need to understand the whole system before I can fix anything." You need to understand one path well; breadth comes with time.
- "Adding more logging everywhere is debugging." Logs help only when guided by a hypothesis; unfocused logging adds cost and noise.
- "If I can't reproduce it locally, I can't debug it." Production telemetry, dumps and correlation IDs are a repro of record.
- "Fixed" means the symptom disappeared. Without a root cause and a regression test, you may have hidden the bug.
- "Asking how the code works is a sign of weakness." Asking after a timeboxed, documented attempt is expected and saves the team time.

## Socratic Check
1. A bug appears only in one region, and only since Tuesday. What two kinds of evidence would you gather before reading any code?
<details><summary>Answer</summary>What changed (deployments, build versions, config or feature-flag changes in that region since Tuesday) and how the failing requests differ from succeeding ones (telemetry filtered by region, build version, correlation ID). Together they turn a vague report into a narrow hypothesis.</details>

2. Why is a failing unit test often a better repro than a list of manual steps?
<details><summary>Answer</summary>It is deterministic, fast to rerun while iterating, proves the fix, and stays in the codebase as a regression guard. Manual steps drift and depend on the environment.</details>

---

## Quick Summary
- Navigate by entry points, one traced request, code search on distinctive strings, tests and git history.
- Get a reliable, minimal repro before fixing; ideally a failing test.
- Use debugger, dumps, structured logs/KQL and bisection to narrow the cause.
- Fix the root cause, add a regression test, and leave better diagnostics behind.

## Next Steps
- Practise: `/learn:practice Navigating & Debugging a Large Codebase`
- Quiz: `/learn:quiz Navigating & Debugging a Large Codebase`
