# Managing Cross-Team Dependencies — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
You own the billing-events component that emits usage records consumed by three downstream teams (invoicing, analytics, and a partner-facing usage API). For a new pricing model, you need two things:

1. A new `meterCategory` field from the upstream metering team's event stream. Their engineer said "should be doable" in a chat two weeks ago. Nothing is in their backlog that you can find.
2. You must add a `discountTier` field and change `quantity` from integer to decimal in *your* emitted events.

Your feature has to reach ring 1 in six weeks. The metering team is mid-way through a compliance deadline. Analytics consumes your events with a strict schema and an exhaustive `switch` on an enum you own.

## Your task
- [ ] Build a dependency table (owner, need, needed-by, commitment status, risk, Plan B) for the upstream and downstream dependencies.
- [ ] Write the message to the metering team's engineer and manager that turns "should be doable" into a real commitment, making it cheap for them to say yes.
- [ ] Classify your two schema changes as breaking or non-breaking and write a migration plan (versioning, dual-emit or new field, consumer notice, contract tests, deprecation timeline).
- [ ] Describe how you decouple your six-week timeline from the metering team (mocks, flags, fallback).
- [ ] Draft the escalation note you'd send if, in week 3, the metering team says it's slipping to week 9. Include options.

## Hints
<details><summary>Hint 1</summary>Changing a field's type is breaking even if values look compatible; a new optional field is usually additive, unless consumers reject unknown fields or switch exhaustively on a new enum value.</details>
<details><summary>Hint 2</summary>A good escalation is a decision request: what is at risk, what has been tried, two or three options with costs, and a recommended option. Agree it with the partner engineer before it goes to managers.</details>

## What good looks like
- Every dependency has a named owner, date, explicit commitment status and a Plan B.
- The ask is small, framed in shared goals, offers concrete help (draft contract, PR, tests) and requests a scheduled work item.
- Type change is recognised as breaking and handled with a new field/version, dual-emit and consumer contract tests; the additive field still accounts for strict consumers.
- Timeline is decoupled with a mock and feature flag, plus a fallback for ring 0/1.
- Escalation is early, joint, non-blaming and offers options with a recommendation.

## When you're done
Run `/learn:practice Managing Cross-Team Dependencies` in Claude Code and paste or point to your answer for feedback.
