# Multi-Year Technical Strategy — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Scenario · **Time:** ~60 min

## Scenario
You are a principal developer on a commerce platform built as a Ruby on Rails modular monolith with sharded databases ("pods"). Leadership wants a three-year technical strategy for **expanding into new markets**. Today:
- Tax, currency and address logic is spread across about 30 components; each new country takes two teams roughly two quarters, mostly spent finding and patching country-specific branches.
- Three teams have independently started building small services for "localization" with overlapping scope.
- Peak season (late November) consumes most platform capacity from September onward each year.
- Product wants five new markets in year one and fifteen by year three.
- A senior leader has suggested "rewriting localization as a separate service platform in year one".

## Your task
- [ ] Write a one-paragraph **diagnosis** with at least two pieces of evidence from the scenario.
- [ ] Write a **guiding policy** of two to four statements, each of which rules something out.
- [ ] List three to five **coherent actions** with an owner type, rough cost and how they reinforce each other. Include explicit **non-goals**.
- [ ] Lay out a **sequence** across three years (half-years for year one) with at least two decision points, and show how peak season shapes it.
- [ ] Define **measures**: at least two leading and two lagging indicators, with a baseline and per-year target.
- [ ] Write the **kill criteria** and a respectful, evidence-based response to the "rewrite as a service in year one" suggestion.

## Hints
<details><summary>Hint 1</summary>"Time to launch a new market" is a natural lagging indicator. A leading indicator could be the share of country-specific branches moved behind one localization component boundary, enforced by dependency checks.</details>
<details><summary>Hint 2</summary>Ask what the first phase delivers if every later phase is cancelled. Consolidating the three overlapping efforts and enforcing one boundary inside the monolith may be useful on its own; a half-finished separate service is not.</details>

## What good looks like
- Diagnosis is specific and evidence-based, not "localization is messy".
- Guiding policy excludes real options (for example, no new localization services until the in-monolith boundary is proven).
- Actions are few, owned, costed and mutually reinforcing; non-goals include something someone currently wants.
- Each phase delivers value alone; risky cutovers avoid the pre-peak window.
- Measures separate adoption from outcome and include baselines.
- Response to the rewrite suggestion acknowledges the goal, compares options with evidence, and offers a decision point where a service could still be chosen.

## When you're done
Run `/learn:practice Multi-Year Technical Strategy` in Claude Code and paste or point to your answer for feedback.
