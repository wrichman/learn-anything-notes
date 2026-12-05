# Design Docs for Features — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 60 → 61: SDE II, Owning Features → Design Docs for Features
> **Level:** intermediate

---

## Positioning

At SDE II you are expected to write the design for your own features and get it reviewed, not just implement someone else's. A clear feature design doc is often the most visible evidence in a promotion discussion that you think before you code and that others trust your judgement.

## Core Mechanism

### What a feature design doc is for

A design doc is a decision record and a review tool. Its job is to (a) get the right people to find problems while they are cheap to fix, and (b) leave a record of *why* the team chose what it did. It is not a spec of every class. A feature doc is typically 2–6 pages; if it's longer, the scope is probably more than one feature.

### The spine: problem → options → decision

1. **Context and problem**: what's broken or missing, for whom, and how you know (support tickets, telemetry, a customer ask). One paragraph. Include a measurable goal.
2. **Goals and non-goals**: non-goals are where most arguments are prevented. "Not supporting cross-tenant export in v1" stops a review going sideways.
3. **Requirements and constraints**: scale (requests/sec, data size), latency budget, compliance (data residency, privacy/GDPR, data classification), back-compat, dependencies on other teams' services.
4. **Options considered**: at least two real options, plus "do nothing" if it's credible. For each: how it works, pros, cons, cost, risk. A doc with one option is a decision looking for a rubber stamp; reviewers notice.
5. **Decision and rationale**: which option, and *which trade-off you accepted*. "We chose B; we accept higher storage cost in exchange for not changing the public API."
6. **Detailed design** for the chosen option: API shapes, data model/schema changes, sequence of calls, failure handling, idempotency and retries.
7. **Cross-cutting concerns**: security (threat model if it crosses a trust boundary), privacy, telemetry (what you'll log and alert on), testing, rollout and flags, migration and rollback.
8. **Open questions**: listed explicitly with owners. Hiding them doesn't make them go away.

### Getting review

- **Pre-socialise**: before a formal review, walk the 1–2 most affected people (your lead, the owner of the dependency you touch) through the draft one-on-one. Big surprises in a review meeting mean this step was skipped.
- **Pick reviewers deliberately**: your lead/senior IC for the design, an owner from every team whose service or contract you change, and security/privacy contacts if data or trust boundaries are involved. Name them in the doc with what you need from each.
- **Ask focused questions**: "Please review the retry semantics in section 6 and the schema change in section 7" gets better review than "PTAL".
- **Run the review well**: send the doc at least a day or two ahead; in the meeting, skip reading it aloud and go straight to open questions and contested decisions; capture decisions and action items in the doc itself.
- **Disagreement**: separate facts from preferences. If it's a fact (will this scale?), get data or prototype. If it's a preference on a reversible choice, the owner decides and moves on. Escalate only for irreversible, high-cost choices, with both options written down fairly.
- **Close the loop**: mark the doc Approved/Final with a date, record what changed because of review, and update it if implementation diverges. A stale doc misleads the next engineer.

### Signals reviewers look for at this level

Honest trade-offs, numbers instead of adjectives ("~2k RPS peak", not "high scale"), failure modes considered, and rollout/rollback planned up front.

## Analogy

A design doc is like an architect's drawings submitted for planning permission. They show what will be built and why, so the inspectors (reviewers) can object to the foundations before concrete is poured.

What it does not cover: planning permission is a one-off gate with a single authority. A design review is collaborative: reviewers often improve the design, not just approve or reject it, and the doc should change as a result.

## Worked Example

**Feature:** let customers of an Azure-hosted service configure webhook notifications when a resource changes state.

```markdown
# Design: Resource State Webhooks (v1)
Status: In review · Author: <SDE II> · Reviewers: <lead>, <eventing team owner>, <security contact>
Review asks: §5 delivery guarantees (eventing owner), §7 secret handling (security)

## 1. Problem
Customers poll our GET API every 30–60s to detect state changes; polling is ~40% of
read traffic and top-3 in support asks. Goal: cut polling traffic 50% in 6 months.

## 2. Goals / Non-goals
Goals: at-least-once delivery within 60s p95; per-resource subscriptions.
Non-goals (v1): ordering guarantees, filtering expressions, cross-subscription fan-out.

## 3. Constraints
~3k state changes/sec peak; must not add latency to the write path; secrets stored
per the team's key-management standard; data stays in the resource's region.

## 4. Options
A. Call webhooks synchronously from the write path. Simple. Couples customer endpoint
   latency/failures to our writes. Rejected.
B. Write change events to an outbox table; worker delivers with retries. No new
   dependency; we own retry/backoff and scaling.
C. Publish to the existing shared eventing service; it handles delivery and retries.
   Least code; adds a dependency and its quotas.

## 5. Decision
C, with an outbox (from B) between our write path and the publisher, so a publisher
outage cannot fail writes. Accepted trade-off: dependency on the eventing team's SLA
and quota process.

## 6. Detailed design ...  ## 7. Security ...  ## 8. Telemetry & alerts ...
## 9. Rollout: flag per subscription, dogfood → 1% → GA; rollback = disable flag.
## 10. Open questions
- Q1: quota for 3k events/sec in the eventing service? Owner: <author>, due <date>.
```

Note what the review asks do: they tell each reviewer exactly where their expertise is needed.

## Common Misconceptions

- **"A longer doc shows more rigour."** Length hides the decision. Reviewers reward clarity and honest trade-offs.
- **"Write the doc after the prototype works, to document it."** Then the doc is a justification, not a review tool. Prototype to answer a specific question, then write the doc.
- **"Approval means everyone agrees."** It means the stakeholders who own affected surfaces have no blocking objections; disagreement on reversible details is fine.
- **"Open questions make me look unprepared."** Listing them with owners looks senior; hiding them looks careless when they surface later.
- **"Only big features need design docs."** Anything that changes a public API, a data schema, another team's contract or a security boundary needs at least a short one.

## Socratic Check

1. Your doc presents one option and a "do nothing" straw man. A reviewer says "I can't evaluate this". Why is that a fair comment?
<details><summary>Answer</summary>Reviewers judge a decision by comparing it with credible alternatives. With only one real option they can't see which trade-offs you accepted or whether a cheaper or safer path exists, so the review becomes an approval rather than an evaluation. Add at least one genuine alternative and state why you rejected it.</details>

2. In review, a principal engineer prefers option B over your option C, but both meet requirements and the choice is reversible. What do you do?
<details><summary>Answer</summary>Ask what concern drives the preference. If it's a fact you hadn't considered (e.g. the eventing service's quota limits), update the analysis. If it's a preference on a reversible choice, record the alternative and reasoning in the doc and, as owner, make the call with your lead's support. Don't escalate a reversible, both-viable choice; save escalation for irreversible, high-cost disagreements.</details>

---

## Quick Summary
- A design doc is a decision record and review tool, not a class-level spec.
- Spine: problem with a measurable goal → goals/non-goals → constraints → ≥2 real options → decision and accepted trade-off → details → open questions.
- Pre-socialise with the most affected people before formal review.
- Name reviewers and give each a specific ask; record decisions in the doc.
- Keep the doc current; mark status and what changed from review.

## Next Steps
- Practise: `/learn:practice Design Docs for Features`
- Quiz: `/learn:quiz Design Docs for Features`
