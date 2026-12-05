# Security & Trust at Commerce Scale — Practice

**Difficulty:** 🔴 Advanced · **Mode:** Scenario · **Time:** ~55 min

## Scenario
Your multi-tenant commerce platform is launching **"Gift cards via API"**: third-party apps can create, look up and redeem gift cards for a shop through the public GraphQL Admin API. The draft design:
- Apps request a new `write_gift_cards` scope; the same scope allows create, lookup by code, and redeem.
- Gift card codes are 8 characters, upper-case letters and digits.
- Lookup returns balance, the buyer's email and the last four orders where the card was used.
- The redeem endpoint has no rate limit "because checkout needs to be fast".
- For debugging, the team plans to log full request and response bodies for the first month.
- Some apps that will use the API also process card payments for gift card purchases through their own flows.
- Launch is planned for three weeks before peak season, when limited-edition drops attract bot traffic.

## Your task
- [ ] Draw (in text) the data flow and trust boundaries.
- [ ] Produce a threat table using STRIDE plus tenant isolation: at least six threats with likelihood, impact and a mitigation each.
- [ ] Estimate the guessing risk: how many possible 8-character codes exist, and what an attacker with 10,000 guesses per second across many IPs could achieve if a shop has 1 million active cards. Propose fixes.
- [ ] Identify the payments-compliance and privacy concerns, and how to keep new systems out of card-data scope.
- [ ] Describe the fraud and abuse controls for redemption, and how you will measure both fraud losses and false declines.
- [ ] Recommend whether to keep the launch date, with your reasoning.

## Hints
<details><summary>Hint 1</summary>36^8 is about 2.8 x 10^12. With 10^6 valid codes, each guess succeeds with probability about 1 in 2.8 million, so 10,000 guesses per second would find a valid code roughly every few minutes without rate limits.</details>
<details><summary>Hint 2</summary>Consider separate scopes for read and redeem, longer codes, per-shop and per-app velocity limits, and returning minimal data on lookup.</details>

## What good looks like
- Trust boundaries include apps, buyers, the API, gift card storage and logs.
- Threats cover enumeration, over-broad scopes, PII disclosure on lookup, cross-shop access, log leakage and bot-driven abuse.
- The guessing math is correct and leads to concrete fixes (longer codes, rate limits, lockouts, monitoring).
- Logging plan excludes sensitive fields; gift card purchases with cards stay with tokenized payment flows.
- Fraud controls are layered and measured on both sides.
- The launch recommendation weighs peak-season risk honestly (for example, launch behind a flag to a few apps, or after peak).

## When you're done
Run `/learn:practice Security & Trust at Commerce Scale` in Claude Code and paste or point to your answer for feedback.
