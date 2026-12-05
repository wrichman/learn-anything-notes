# Code Review & Mentoring Juniors — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 61 → 62: Owning a Component → Code Review & Mentoring Juniors
> **Level:** intermediate

---

## Positioning
At 62 your impact starts to be measured partly through other people: the quality of what merges into your component and how fast the 59/60 engineers around you grow. Reviews and pairing are the two everyday levers, and "made others better" is one of the clearest signals a Senior SDE Connect can show.

## Core Mechanism

### Review for design, not style
- **Automate style away.** Formatting, naming conventions and simple lint rules belong in `.editorconfig`, analyzers (Roslyn/StyleCop, ESLint) and PR build validation. If a human is commenting on brace placement, the tooling is missing; fix that once instead of commenting forever.
- **Review in order of cost-to-change-later:**
  1. *Problem and approach:* does this PR solve the right problem? Is there a design doc or work item, and does the change match it?
  2. *Contracts and data:* public APIs, wire formats, schema/storage changes, config flags. These are the hardest to undo once shipped to other teams or persisted data.
  3. *Failure behaviour:* timeouts, retries, idempotency, concurrency, partial failure, what happens on rollback.
  4. *Operability:* telemetry for the new path, feature flag / safe deployment (ring-based rollout), a way to turn it off.
  5. *Security and privacy:* input validation, authZ checks, secrets, customer data in logs.
  6. *Tests:* do they test behaviour and edge cases, or just restate the implementation?
  7. *Readability:* only then naming and structure, and only where it affects understanding.
- **Label your comments** so authors know what is blocking: e.g. `blocking:`, `suggestion:`, `nit:`, `question:`, `praise:`. Approve-with-suggestions when nothing is blocking; don't hold a PR hostage to preferences.
- **Ask, explain, link.** "What happens if the downstream call times out after we've written the row?" teaches more than "add a transaction". Link to the doc, TSG or prior incident that motivates a rule.
- **Mind latency and size.** Respond within about a working day; ask for large PRs to be split (refactor PR, then behaviour PR). For a big design issue, move to a call or a short design discussion instead of 40 comments.
- **Calibrate to the author.** For a junior: fewer, deeper comments with the reasoning; for a peer: concise. Never review the person ("this is sloppy"); review the code.

### Pairing
- **When to pair:** onboarding to the component, a first on-call/debugging session, a gnarly change touching contracts, or when a review thread has gone past a few round trips.
- **Driver/navigator:** the junior drives (types) as much as possible; you navigate by asking questions. If you take the keyboard, they learn to watch, not to do.
- **Think aloud:** narrate how *you* decide, e.g. "I'm checking the trace first because..." That transfers judgment, which is the scarce skill, not just the fix.
- **Timebox and debrief:** 60-90 minutes, then a 5-minute "what would you do differently?" and a written follow-up (one or two things to practise).
- **Grow ownership:** move from pairing on the task → reviewing their plan before code → reviewing only the PR → them reviewing others. Track it; that progression is evidence of mentoring impact for both of your Connects.

## Analogy
A good reviewer is an editor, not a proofreader. The proofreader fixes commas (the spellchecker should do most of that); the editor asks whether the chapter makes the argument, whether the structure holds, and what the reader will misunderstand. Pairing is the editor sitting with the writer while they draft.
**What it does not cover:** an editor rarely carries the pager for the book. You do: you will be on call for this code, so failure behaviour and operability matter in a way prose never has to.

## Worked Example
A 59 SDE opens a PR adding an `ExportReport` endpoint. It has 22 files, inconsistent naming and a new `Status` field on a shared contract. A style-first reviewer leaves 30 nit comments. A design-first review looks like:

```text
PR summary comment (reviewer):
Thanks — the core export logic reads well and the tests on the paging logic are great (praise).

blocking: `ReportStatus` is added to the shared `ReportContract` that two partner
  teams deserialize. Adding an enum value can break their strict deserializers.
  Can we make it additive-safe (string, or a versioned field) and post in the
  contract channel? Happy to pair on this tomorrow for 30 min.
blocking: Export runs synchronously in the request; a large tenant could exceed
  the 30 s front-door timeout. What happens to a half-written blob if the client
  disconnects? Consider a queued job + status polling (see design doc §3).
suggestion: Add a counter + duration histogram for exports and a log with the
  correlation ID on failure; we'll need it on call.
question: Is this behind the `ExportV2` feature flag for ring rollout?
nit (non-blocking): naming inconsistencies — I've opened a small PR to enable
  the analyzer rule so we stop catching these by hand.
```

Then you pair for 45 minutes on the async job design with the junior driving, and in their next PR they proactively add the flag and telemetry. Connect evidence: "Raised review bar on component: introduced analyzer rules, design-first review checklist; mentored two 59s to independently ship flagged, instrumented features."

## Common Misconceptions
- "More comments means a more thorough review." Many nits bury the one comment that prevents an incident.
- "Approving fast is being nice." Rubber-stamping a contract or data change creates problems that are expensive later.
- "Pairing means I code while they watch." The learner should drive; you navigate with questions.
- "Mentoring is extra-curricular." At 62 it is part of the impact expected, and it should show up in Connects with evidence.
- "Blocking on my preferred style is upholding standards." Standards that matter should be codified in tooling or a team guide.

## Socratic Check
1. A PR is technically fine but you would have designed it differently (e.g. a strategy pattern instead of a switch). Block, suggest, or say nothing?
<details><summary>Answer</summary>Usually a labelled, non-blocking `suggestion:` with the reasoning, and approve. Block only if your alternative avoids a concrete cost (a contract that is hard to change, a correctness or operability risk). Blocking on preference slows the team and teaches juniors to optimise for your taste rather than for outcomes.</details>

2. A review thread with a junior has gone back and forth six times on the same point. What do you do?
<details><summary>Answer</summary>Stop commenting and move to a short call or pairing session; text has failed. Agree the approach together, have them drive the change, then summarise the decision in the PR so the reasoning is recorded. Afterwards consider whether a doc, example or tooling rule would prevent the confusion next time.</details>

---

## Quick Summary
- Push style into tooling; spend human review on problem, contracts, failure modes, operability, security and tests.
- Label comments by severity, explain the why, keep turnaround and PR size small.
- Pair with the junior driving, think aloud, timebox and debrief.
- Grow ownership step by step and record it; mentoring impact is expected evidence at 62.

## Next Steps
- Practise: `/learn:practice Code Review & Mentoring Juniors`
- Quiz: `/learn:quiz Code Review & Mentoring Juniors`
