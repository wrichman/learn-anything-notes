# Communicating with Executives — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
Your team operates a regional data-replication service. You have found that the current design cannot meet a new data-residency requirement for a sovereign-cloud customer segment, which is a stated priority for your CVP. You have three options:
- **A.** Patch the current design with per-region exclusion rules: ~1 semester, 3 engineers, but adds operational complexity and does not scale to further regions.
- **B.** Re-architect replication around a region-scoped control plane: ~3 semesters, 7 engineers, cleanly supports future residency rules.
- **C.** Decline the segment for now.

You also need to disclose that a related replication bug caused two customer-visible incidents last month. You have 15 minutes in next week's LT review.

## Your task
- [ ] Write the **one-page summary** in BLUF form, with an options table, recommendation, risks and next steps.
- [ ] Rewrite these three engineering phrases in business terms: "p99 replication lag 40 min", "3 Sev2s in 60 days", "control-plane coupling".
- [ ] Write the **first 60 seconds** of what you will say in the room.
- [ ] List who you will **pre-wire** before the meeting and what you need from each.
- [ ] Draft the **follow-up message** you would send after the meeting, assuming the CVP picks a hybrid (A now, B starting next semester).

## Hints
<details><summary>Hint 1</summary>The incidents are bad news that belongs near the top if they bear on the decision, not hidden at the end.</details>
<details><summary>Hint 2</summary>The hybrid is plausible. Have you shown what A-then-B costs vs B alone, including throwaway work?</details>

## What good looks like
- The ask and deadline are in the title or first two lines.
- Options include cost, benefit and risk, and "do nothing" or decline is honestly evaluated.
- A clear recommendation with a confidence statement.
- Engineering metrics are translated into customer and business impact.
- Bad news is disclosed directly with mitigation.
- Follow-up captures decision, owners, dates and open risks.

## When you're done
Run `/learn:practice Communicating with Executives` in Claude Code and paste or point to your answer for feedback.
