# Prioritization & Tradeoffs with PM — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~35 min

## Scenario
Your team of five owns a notification service used by several Microsoft 365-style workloads. The semester plan is committed. Two weeks in, your PM brings a request from a partner team: add per-user quiet hours, "needed for a customer commitment next quarter". At the same time your on-call data shows the service had three Sev2 incidents in the last 60 days, all from the same retry-storm pattern against a downstream dependency, and the 30-day availability SLO (99.95%) has consumed about 80% of its error budget. The planned work includes a reliability item (client-side backoff + circuit breaker, ~3 engineer-weeks) and two features.

## Your task
- [ ] Write a short tradeoff analysis (scope / quality / time) listing at least three options with cost and risk.
- [ ] Draft the message to your PM that says "not this, now" or "yes if" with data, ending with a recommendation and a decision date.
- [ ] List which items you treat as non-negotiable and why.
- [ ] Write the "below the line" entry for whatever gets deferred, including the reason and when it will be revisited.

## Hints
<details><summary>Hint 1</summary>Ask what kind of date "next quarter" is: a contractual commitment, a partner's own plan, or an estimate? The answer changes which lever is cheapest.</details>
<details><summary>Hint 2</summary>The error-budget burn and the repeated Sev2 pattern are your strongest data. Is there a slice of quiet hours that is much cheaper than the full feature?</details>

## What good looks like
- The PM's goal is restated accurately before any pushback.
- Costs are quantified (engineer-weeks, displaced work, risk) and evidence is cited (incident count, error budget, usage).
- At least one option preserves the customer outcome with a smaller slice.
- The reliability fix is protected with a clear rationale, not just preference.
- The message ends with a recommendation, a decision owner and a date.
- Tone is collaborative; it reads as a partner, not a gatekeeper.

## When you're done
Run `/learn:practice Prioritization & Tradeoffs with PM` in Claude Code and paste or point to your answer for feedback.
