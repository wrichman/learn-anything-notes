# Leading a Multi-Engineer Project — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
You are named technical lead for "returns label in app": customers start a return in the mobile app and get a QR code instead of printing a label. You have two quarters (26 weeks). The people and constraints:

- Your team: Engineer P (strong, 4 years on the team), Engineer Q (joined 3 months ago, eager), Engineer R (solid, but on-call in weeks 6 and 16), and you.
- Mobile team: one engineer (S) is available half-time from week 8; they need an API contract and designs by week 6.
- Carrier integration: QR codes must be generated through an external carrier API that nobody on the team has used; its sandbox has rate limits and unclear error codes.
- Security review is required because return labels include customer addresses; reviews typically take three to four weeks once submitted.
- Peak return volume is in the four weeks after the year-end holidays, which begin in week 20.

## Your task
- [ ] Break the project into four to six components and assign an owner to each, with one sentence explaining each assignment (including a stretch for Q).
- [ ] Define five demonstrable milestones with target weeks, starting with a thin end-to-end slice.
- [ ] Write a risk register with at least four risks: likelihood, impact, owner, mitigation and a trigger.
- [ ] Identify the critical path and the long poles you start in weeks 1-2.
- [ ] Describe how you will inspect progress without micromanaging (rituals, cadence, what you review).
- [ ] Write the week-10 status update assuming the carrier sandbox has been unreliable and the carrier component is one week behind.

## Hints
<details><summary>Hint 1</summary>The carrier API is the biggest unknown. A one-week spike in weeks 1-2 that generates one real QR code in the sandbox de-risks more than any amount of planning.</details>
<details><summary>Hint 2</summary>Work backwards from week 20: a launch must be stable before peak returns, which means security review must be submitted early enough to finish with margin.</details>

## What good looks like
- Components align with team boundaries; the mobile contract is agreed by week 6.
- Each component has a single owner; Q's stretch has more frequent check-ins and a lower-risk blast radius.
- Milestones are demos or tests, not percentages; the first is an end-to-end slice.
- Risks are ranked with concrete triggers and named owners; the carrier API and security review are front-loaded.
- Inspection uses design reviews, weekly one-to-ones and milestone demos rather than daily task checks.
- The week-10 update is honest (yellow), quantified and offers options with a recommendation.

## When you're done
Run `/learn:practice Leading a Multi-Engineer Project` in Claude Code and paste or point to your answer for feedback.
