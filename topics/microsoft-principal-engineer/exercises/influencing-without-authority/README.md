# Influencing Without Authority — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
Your org runs five services that each authenticate to downstream dependencies with long-lived secrets stored in config. After a near-miss in a security review, you want all five teams to move to managed identities with a shared library your team maintains. You manage none of these teams. Two leads are supportive, one says "no capacity until next semester", one thinks their current approach is fine, and one has not responded. Semester planning starts in three weeks; the architecture review that could endorse the plan meets in four.

## Your task
- [ ] Build a stakeholder map: for each team, what they own, what they are measured on, likely objection, and what they gain.
- [ ] Write a one-page proposal with: TL;DR ask (decision, decider, date), problem with data, goals/non-goals, at least three options including "do nothing", recommendation, per-team cost and benefit, open questions.
- [ ] Write the pre-wire message you would send to the "no capacity" lead before the review.
- [ ] Describe your plan if the skeptical team still disagrees after the review: who decides, and the escalation note you would write jointly with them.

## Hints
<details><summary>Hint 1</summary>Plan around the calendar: get the work into the partner teams' semester planning, not just approved at the review. What can you offer to make the first step nearly free for them?</details>
<details><summary>Hint 2</summary>For the skeptic, ask what would make them say no and steelman their position in the doc. A joint escalation presents both options fairly and names the decision needed.</details>

## What good looks like
- The ask is in the first lines, with a named decider and a date.
- The problem is quantified (incidents, audit findings, risk) and the options are compared honestly, including "do nothing".
- Each team's cost and benefit is stated in terms of what that team is measured on.
- Pre-wiring happens before the group review; the message is short, respectful and offers concrete help (for example, your team writes the first PR).
- Decision rights and escalation are explicit and transparent; dissent is recorded, not hidden.

## When you're done
Run `/learn:practice Influencing Without Authority` in Claude Code and paste or point to your answer for feedback.
