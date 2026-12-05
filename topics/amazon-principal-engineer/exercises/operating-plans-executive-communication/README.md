# Operating Plans & Executive Communication — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Scenario · **Time:** ~60 min

## Scenario
You are the principal engineer for a 45-engineer organization that runs a subscription billing platform. It is annual planning season. The draft plan, written by product managers, includes:

- Three new features requested by sales, using all 45 engineers for the full year.
- No line item for on-call or maintenance; last year about 30% of engineering time went to operations, security patches and compliance work.
- A single headcount request: "+10 engineers to go faster".

Technical facts you know: the billing database will reach its storage and write-throughput ceiling at about 1.5x current volume, which the growth forecast reaches in roughly 9-12 months. Last year there were two Sev-1s from failed invoice runs, each delaying invoices for many customers for most of a day. A managed service could replace the in-house scheduler, saving maintenance but requiring a 2-quarter migration. New hires typically take a quarter to recruit and another quarter to become fully productive.

You have 30 minutes in the planning review with the org's director and VP.

## Your task
- [ ] Rewrite the plan's capacity section to show the keep-the-lights-on baseline and the realistic capacity for new work.
- [ ] Write three headcount options (current, +N, −N), each with what is delivered, what is deferred, and the residual risk.
- [ ] Write the risk section for the database ceiling: likelihood, impact, time window, trigger to watch, mitigation, owner, cost and the decision you need from leadership.
- [ ] Write the one-paragraph bottom line that opens your section of the document.
- [ ] Prepare direct answers to two likely executive questions: "Why can't we just do the features first?" and "Are you sure about the timeline?"

## Hints
<details><summary>Hint 1</summary>With ~30% on KTLO, 45 engineers is roughly 31 engineers' worth of new-work capacity, before ramp-up of any new hires.</details>
<details><summary>Hint 2</summary>The database ceiling is a dated risk with a clear trigger (volume growth). Frame its mitigation as protecting the revenue the features are meant to grow.</details>

## What good looks like
- Capacity math is explicit and honest, including KTLO and new-hire ramp time.
- Headcount options are tied to outcomes and risks, and consider cheaper alternatives (scope, sequencing, the managed scheduler).
- Risk is quantified with a trigger, mitigation, owner and a clear ask.
- The bottom line leads with the decision and recommendation in plain language.
- Executive answers are direct first, state confidence, and offer a decision rather than defending a position.

## When you're done
Run `/learn:practice Operating Plans & Executive Communication` in Claude Code and paste or point to your answer for feedback.
