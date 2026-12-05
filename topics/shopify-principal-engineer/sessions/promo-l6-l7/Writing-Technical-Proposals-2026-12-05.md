# Writing Technical Proposals — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L6 → L7: Staff Developer, Technical Leadership → Writing Technical Proposals
> **Level:** intermediate

---

## Positioning
At L6 you write design notes for your own project, mostly for your team. At L7 your proposals (often called RFCs) shape decisions that other developers and adjacent teams must live with, and in a remote-first company they are reviewed asynchronously by people you may never meet live. The bar shifts from "is my design sound?" to "can a busy reader across time zones understand the problem, see the real options, and decide, without a meeting?"

## Core Mechanism

### 1. RFC structure: lead with the decision
A structure that works for most technical proposals:
1. **Summary (3-5 sentences).** The problem, the proposal, the decision you need, and by when. Many readers stop here; it must stand alone.
2. **Context and problem.** What is happening now, with evidence: incident counts, latency percentiles, developer hours lost, merchant impact. Why it matters now.
3. **Goals and non-goals.** Measurable goals ("p99 below 300 ms at 3x last peak"), and what is explicitly out of scope.
4. **Proposal.** Enough design to evaluate: boundaries, data flow, interfaces, failure modes, rollout and rollback. Diagrams or short code/schema snippets where they save words.
5. **Alternatives considered.** See below; this section is where reviewers decide whether to trust you.
6. **Risks, open questions, and rollout plan.** What could go wrong, what you do not know yet, how you will ship incrementally (flags, percentage rollouts, migrations in expand/backfill/contract order).
7. **Decision log.** Who decided what, when, and what changed after review.

Keep it as short as the decision allows. A two-page RFC that gets read beats a twelve-page one that gets skimmed.

### 2. Alternatives considered: honest, not decorative
- **Include the real competitors.** Always include "do nothing / keep the current approach" with its actual cost. Include the option a smart skeptic would propose.
- **Compare on the same criteria.** A small table works: merchant impact, reliability at peak, effort, operational burden, reversibility, fit with existing architecture.
- **Steelman before rejecting.** State each alternative in the form its strongest advocate would accept, then give the specific reason it loses. "Too complex" is not a reason; "requires a second datastore the team would operate on call" is.
- **Say what would change your mind.** "If write volume grows past N, option B becomes preferable." This invites useful review instead of positional argument.
- **Strawmen backfire.** Reviewers who notice a weak alternative section assume the analysis was done after the decision.

### 3. Async review: design the process, not just the document
- **Name reviewers and roles.** Who must approve (owners of affected components), who should review (domain experts), who is informed. Ask each for a specific kind of feedback.
- **Set a review window and decision date.** Long enough for every time zone to read (several working days), short enough to keep momentum.
- **Use comment threads, then resolve them.** Each thread ends with a change to the doc, a written reply, or an explicit "disagree, decided X because Y." Do not leave threads open-ended.
- **Escalate to a call only when writing stalls.** A short synchronous discussion is fine for a deadlock; write the outcome back into the doc so absent people see it.
- **Record the decision where it will be found.** Update the status (Draft → In review → Accepted/Rejected/Superseded) and link it from the code or project tracker.

### Proposal checklist
Summary that stands alone; evidence; measurable goals; non-goals; failure modes; rollout and rollback; real alternatives including "do nothing"; open questions; named reviewers; decision date; decision log.

## Analogy
An RFC is like a well-run architectural tender: the client states the requirements, considers several real bids side by side on the same criteria, and records why the winner was chosen so that later disputes can refer back to it.

What it does NOT cover: in a tender the bidders are separate parties; in an RFC the author writes every alternative, which is exactly why the discipline of steelmanning the options you are rejecting matters so much.

## Worked Example
A staff developer proposes moving abandoned-cart email scheduling from a cron-style batch to event-driven jobs.

```text
RFC: Event-driven abandoned-cart scheduling     Status: In review
Decision needed by: Thursday, end of day in the earliest reviewer time zone

Summary
  Our nightly batch scans all carts and sends abandoned-cart emails up to
  24h late, and during flash sales the scan runs for hours and competes with
  checkout queries. We propose enqueueing an idempotent delayed job when a
  cart goes idle. Need approval from Cart and Notifications owners.

Goals        Emails within 1h of abandonment; no batch scans of carts tables
Non-goals    Changing email content or merchant settings

Alternatives
  Option            Latency  Peak load on DB  Effort  Ops burden  Reversible
  A Do nothing      ~24h     High (scan)      None    Known       n/a
  B Faster batch    ~1h      Higher (hourly)  Low     Low         Yes
  C Delayed jobs *  ~1h      Low              Medium  Medium      Yes (flag)
  D New service     ~1h      Low              High    High        Hard
  B rejected: hourly scans multiply the load that hurt us last peak.
  D rejected: same outcome as C plus a new deploy target and on-call surface.
  We would revisit D if more than 3 teams need delayed scheduling.

Rollout  Flag per shop; 1% -> 10% -> 100%; batch kept as fallback for 2 weeks
Open questions  Q1 dedupe key for carts edited after enqueue? (Cart team)
```

Note that each rejected option has a concrete reason, and the doc states when its conclusion would change.

## Common Misconceptions
- "Longer RFCs look more rigorous." Length hides the decision; put the decision first and cut what does not change it.
- "The alternatives section is a formality." It is the main evidence that the proposal was reasoned, not assumed.
- "Async review means waiting for silence." Silence is not approval; name approvers and set a decision date.
- "Comments are attacks to defend against." Treat them as free review; resolve each with a change or a reasoned reply.
- "Once accepted, the RFC is done." Update status and the decision log so future readers know what was actually built.

## Socratic Check
1. Your RFC has been open for two weeks with three unresolved threads and one approver who has not commented. What do you do?
<details><summary>Answer</summary>Restate the decision date, summarise each open thread with a proposed resolution, and ask the silent approver directly for a specific review (or a delegate). If a thread is a genuine deadlock, hold a short call with only the people involved, then write the outcome and rationale back into the doc and update the decision log.</details>

2. Why include "do nothing" as an alternative even when the current approach is obviously painful?
<details><summary>Answer</summary>It forces you to quantify the cost of the status quo, which is the baseline every other option is measured against. It also guards against proposals whose benefit is smaller than their cost and risk, and it shows reviewers you considered not acting.</details>

---

## Quick Summary
- Lead with a stand-alone summary that names the decision needed and the deadline.
- Back the problem with evidence and set measurable goals and non-goals.
- Present real alternatives, including "do nothing", compared on shared criteria and steelmanned before rejection.
- Run async review deliberately: named reviewers, a review window, resolved threads, a decision date.
- Record the decision and keep the RFC's status current.

## Next Steps
- Practise: `/learn:practice Writing Technical Proposals`
- Quiz: `/learn:quiz Writing Technical Proposals`
