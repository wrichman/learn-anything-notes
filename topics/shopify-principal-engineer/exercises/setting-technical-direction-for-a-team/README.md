# Setting Technical Direction for a Team — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
You have just become the staff developer on a six-person team that owns the discounts area of a large Rails modular monolith. What you find in your first month:

- Discount evaluation runs synchronously at checkout. During last year's peak-season flash sales, p99 latency for discount evaluation tripled on the largest shops.
- Four other components call discount models directly instead of a public interface. A dependency checker reports 47 boundary violations, all currently in "warning" mode.
- The test suite for the component takes 14 minutes; two tests are known to be flaky and are retried automatically.
- There are 23 feature flags in the component; 15 have been fully rolled out for more than six months.
- An old promotional-code importer is ugly, has no tests, and runs about once a quarter without incident.
- Product's roadmap for the next two quarters: stackable discounts (touches evaluation) and a new discount type for B2B buyers.

The team asks you: "What should we be working toward, and what do we fix first?"

## Your task
- [ ] Write a one-page technical direction: why now, target state (3-5 concrete statements), 3-5 principles, and at least two non-goals.
- [ ] Build a debt register for the issues above with interest (high/medium/low), risk, trigger, and smallest next step. Explicitly choose at least one item *not* to fix now and justify it.
- [ ] Sequence the next three quarters, attaching debt work to the two roadmap projects where it makes sense.
- [ ] Choose three indicators you will report in your regular project updates, with current and target values where known.
- [ ] Describe how you will get the team's input and agreement (format, timeline, how you handle a developer who strongly prefers extracting a separate service).

## Hints
<details><summary>Hint 1</summary>Ask which debt sits on the path of stackable discounts. Work that has to touch evaluation anyway is the cheapest moment to make it fast and to tighten its interface.</details>
<details><summary>Hint 2</summary>Removing fully rolled-out flags is low-risk, high-clarity work that a newer developer can own. The quarterly importer is ugly but has low interest.</details>

## What good looks like
- Target state is concrete enough that a reviewer can tell whether a PR moves toward it.
- Principles rule out plausible alternatives (e.g. "extend the component rather than extract a service") instead of restating good practice.
- Debt is prioritised by interest, risk and timing rather than ugliness; at least one item is consciously deferred with a revisit trigger.
- Peak-season readiness for discount evaluation is scheduled before peak, not during it.
- Boundary enforcement is incremental (one consumer or package at a time), with the consuming teams involved.
- The plan for team input is written and asynchronous-friendly, with a clear decision date and a respectful path for dissent.

## When you're done
Run `/learn:practice Setting Technical Direction for a Team` in Claude Code and paste or point to your answer for feedback.
