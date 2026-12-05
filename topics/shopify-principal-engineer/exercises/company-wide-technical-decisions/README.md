# Company-Wide Technical Decisions — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Hands-on code · **Time:** ~50 min

## Scenario
Your commerce platform sends transactional email (order confirmations, shipping updates) for millions of shops. Today an in-house delivery system handles it; it needs a rewrite to support per-shop sending domains and better deliverability. Options:
- **Build:** rewrite in-house. 5 developers for 3 quarters, then 2 developers per year to operate and maintain, plus infrastructure cost.
- **Buy:** a hosted email provider with usage-based pricing per thousand messages. Integration takes 2 developers for 1 quarter, then 0.5 developer per year. Volume grows about 40% per year, and peak season roughly triples volume for two weeks.
- **Hybrid:** buy, behind an internal `Mailer` interface, with the option to move high-volume streams in-house later.

Data-residency rules in some markets require that email content for those merchants is processed in-region.

## Your task
- [ ] Open `starter.py` and implement `tco_build`, `tco_buy`, `cheaper_option` and `classify_door` so the self-checks pass (`python3 starter.py`).
- [ ] Use the functions (with your own assumed developer cost and per-message price) to compare a 3-year TCO, and state which inputs the answer is most sensitive to.
- [ ] Classify each sub-decision as a one-way or two-way door: the provider choice, the `Mailer` interface, the per-shop sending-domain DNS setup merchants must perform, the email template format exposed to apps.
- [ ] Write an ADR (context, door type, options, decision, consequences, revisit triggers, consulted groups).
- [ ] Explain how the data-residency rule and peak season change the decision.

## Hints
<details><summary>Hint 1</summary>Usage costs compound with growth: year n volume = base x (1 + growth)^(n-1). Build costs are front-loaded, then flat.</details>
<details><summary>Hint 2</summary>Anything merchants or third-party apps must change on their side (DNS records, template formats) is much harder to reverse than an internal provider swap.</details>

## What good looks like
- TCO includes maintenance and integration, not only fees or initial build; the horizon is stated.
- Sensitivity is named (volume growth, price per message, developer cost).
- Merchant- and app-facing contracts are identified as one-way doors; the provider behind an interface as a two-way door.
- The ADR has concrete revisit triggers (cost threshold, deliverability SLA, residency coverage).
- Peak-season reliability and in-region processing are treated as requirements, not afterthoughts.

## When you're done
Run `/learn:practice Company-Wide Technical Decisions` in Claude Code and paste or point to your answer for feedback.
