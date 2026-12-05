# Raising the Engineering Bar — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
You are the senior IC across four teams (about 30 engineers) that own a set of Azure-hosted services. In the last six months: 9 Sev2 incidents (4 from unbounded retries or missing timeouts, 3 from config pushes without staged rollout, 2 unrelated), median PR review wait of 3 days, an integration test suite that fails spuriously on about a quarter of runs, and a worker service running on a runtime that reaches end of support in eight months. Leadership will give you one slot in semester planning to propose standards and tech-debt investment.

## Your task
- [ ] Draft at most three engineering standards. For each: the why (with data), the rule, how it is enforced (tooling, gate, template), and what it does not cover.
- [ ] Write a ranked tech-debt table with interest (measured), fix cost, deadline if any, and priority, then the capacity you ask for and how it is protected.
- [ ] Rewrite this review comment so it teaches and has a severity label: `This is wrong, use the retry helper.`
- [ ] Define how you will measure, one semester later, whether the bar actually went up.

## Hints
<details><summary>Hint 1</summary>Group incidents by root-cause class. A class that recurs across teams is a candidate for a standard enforced by tooling, not a reminder email.</details>
<details><summary>Hint 2</summary>Dated debt (end-of-support runtimes, compliance) is prioritised by its deadline, not its ROI. Everything else ranks by interest × how often the area changes, against cost.</details>

## What good looks like
- Few standards, each tied to real incidents, automated where possible, and with a named owner and review cadence.
- Debt priorities use measured interest (incidents, on-call hours, rerun time) and treat hard deadlines separately.
- The capacity ask is explicit and pitched in business terms (fewer outages, faster delivery, compliance).
- The review comment has a severity label, explains the failure mode, links to the standard and proposes a fix.
- Success measures are concrete: incident rate by class, PR wait time, flaky-rerun rate, runtime migrated by date.

## When you're done
Run `/learn:practice Raising the Engineering Bar` in Claude Code and paste or point to your answer for feedback.
