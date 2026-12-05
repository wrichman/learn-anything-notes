# Merchant-Focused Development — Practice

**Difficulty:** 🟢 Beginner · **Mode:** Scenario · **Time:** ~35 min

## Scenario
Your team owns inventory in the admin. You are assigned this ticket:

```text
Title:  Low-stock email alerts
Body:   Merchants want to know when products run low. Send an email when a variant's
        available quantity drops below 5. Should be quick.
```

You know a few things: merchants range from a single-location shop with 20 products to brands with 80,000 variants across 15 locations; some merchants sell made-to-order items that always show 0 available; staff accounts can have limited permissions; and a big seasonal sale starts in five weeks. A few support tickets mention "I didn't notice we sold out until customers complained" and "I already get too many emails from my store".

## Your task
- [ ] Restate the merchant problem in one or two sentences, in the merchant's words.
- [ ] List at least four merchant segments or situations where the ticket as written would behave badly, and what you would do for each.
- [ ] Propose the default behaviour for existing merchants and justify it.
- [ ] Define success: one primary outcome metric, two or three guardrails, the comparison you will use, and when you will read the result (considering the upcoming sale).
- [ ] Write the three questions you would ask your product manager or a merchant-research partner before starting.
- [ ] Draft the two-paragraph impact summary you hope to write eight weeks after launch, with placeholders for the numbers.

## Hints
<details><summary>Hint 1</summary>Think about scale (80,000 variants dropping below 5 during a sale could mean thousands of emails), meaning (a fixed threshold of 5 means different things for different products), and who receives it (permissions, multiple staff).</details>
<details><summary>Hint 2</summary>"Merchants open the alert" is output. What outcome do merchants actually want: fewer stock-outs, faster reorders, fewer buyer complaints?</details>

## What good looks like
- Problem statement is about the merchant's outcome, not the mechanism.
- Edge cases cover large catalogues, made-to-order or untracked inventory, multi-location, notification fatigue, permissions and peak-season volume.
- Default is opt-in or digest-based for existing merchants, with configurable threshold, and the reasoning is explicit.
- Success metric is an outcome with guardrails (unsubscribe or disable rate, support tickets, email volume, job latency) and a cohort comparison that avoids the sale period or accounts for it.
- Impact summary combines numbers and a merchant story and names a follow-up.

## When you're done
Run `/learn:practice Merchant-Focused Development` in Claude Code and paste or point to your answer for feedback.
