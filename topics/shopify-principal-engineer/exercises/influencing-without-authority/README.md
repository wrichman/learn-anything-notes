# Influencing Without Authority — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
You are a senior staff developer on the checkout platform group. You want five teams to adopt a shared approach for calling external providers (payments, tax, shipping rates, fraud checks, address validation): standard timeouts, circuit breakers, and a per-provider fallback, because inconsistent handling caused cascading slowdowns at last peak season.

What you know:
- **Payments**: had the worst incident; tech lead is supportive but the team is overloaded.
- **Tax**: already built their own circuit breaker and is proud of it; their tech lead thinks a shared library is "unnecessary coupling".
- **Shipping**: product lead has committed the team's next quarter to a merchant-facing launch.
- **Fraud**: small team; calls one provider; low incident history.
- **Address validation**: new team, eager, no existing pattern.
- None of these teams report to you. Peak season is four months away.

## Your task
- [ ] Build a stakeholder map: for each team, what they care about, the cost of adoption to them, the likely objection, and who influences their priorities.
- [ ] Write the sequence of your first five weeks: who you talk to one-on-one first, which team pilots, when the RFC goes out, and where (if anywhere) you need a sponsor.
- [ ] Write a response to the Tax tech lead's objection that takes it seriously, and propose how their existing circuit breaker could shape or become the shared approach.
- [ ] Write the first paragraph of your RFC summary using evidence from the teams' own incidents and the pilot, with a clear ask.
- [ ] Decide which team, if any, you will not push to adopt now, and write the rationale and revisit trigger.

## Hints
<details><summary>Hint 1</summary>The most persuasive evidence will be a pilot result from a team that wanted the change. Which team has the least to lose and most to gain from going first?</details>
<details><summary>Hint 2</summary>The Tax team's work could become the starting point of the shared approach. Crediting existing work often turns an opponent into a co-author.</details>

## What good looks like
- The plan starts from each team's problems and costs, not your solution.
- Key stakeholders see the proposal privately before any large review.
- A low-risk early adopter produces evidence; adoption cost is lowered with pairing or tooling.
- Objections are treated as information and incorporated with credit.
- Sponsorship is used for real priority conflicts (e.g. Shipping's committed roadmap) with a clear, coalition-backed ask.
- At least one team is consciously not pushed now, with a reason and trigger.

## When you're done
Run `/learn:practice Influencing Without Authority` in Claude Code and paste or point to your answer for feedback.
