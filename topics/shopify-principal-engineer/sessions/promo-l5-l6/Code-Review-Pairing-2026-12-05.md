# Code Review & Pairing — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L5 → L6: Senior Developer, Owning Projects → Code Review & Pairing
> **Level:** intermediate

---

## Positioning
At L5 your reviews catch bugs and style issues in the lines that changed. At L6 your reviews shape design: you ask whether the change belongs in this component, whether it is safe to deploy and roll back, and whether it will survive peak traffic, and you do it in a way that makes the author better rather than defensive. You also use pairing deliberately to unblock people and spread knowledge. In a remote-first company (Shopify publicly describes itself as "digital by design"), review comments and pairing sessions are a large part of how you lead without a title, and how others experience working with you.

## Core Mechanism

### 1. Review for design
- **Read the description and the problem first.** Before reading the diff, ask: what is this for, and is this the right approach? A perfect implementation of the wrong design is still wrong. If the approach is off, say so early and in one comment, not in forty line comments.
- **Review in layers.** (1) Problem and approach. (2) Boundaries: right component, public APIs, new dependencies. (3) Correctness and safety: edge cases, idempotency, concurrency, data migrations, rollout and rollback. (4) Operability: logs, metrics, alerts, performance at large shops and peak load. (5) Tests: do they cover the behaviour and the bug? (6) Readability and naming. Leave style to linters such as RuboCop.
- **Ask the deployability questions.** Can this merge and deploy alone? Does it work while old code is still running? Is it behind a flag? What happens on rollback? What does a shop with 100,000 products experience?
- **Size matters.** If a PR is too big to review carefully, the most useful review is a request to split it, with a suggested split.
- **Approve with conditions when appropriate.** "Approved; please add the index before rolling out past 10%" keeps work moving while being clear.
- **Be fast.** Slow reviews block shipping in a continuous deployment culture. Aim to respond within a working day, and say so if you need more time.

### 2. Pairing to unblock
- **Use pairing for the right problems.** Someone stuck for more than a few hours, an unfamiliar part of the codebase, a tricky debugging session, or a design that is easier to sketch together than in comments. Pairing on routine work is usually not the best use of two people.
- **Let them drive.** The person learning should usually have the keyboard; you navigate by asking questions ("What would you check next?", "Where does this value come from?"). Grabbing the keyboard solves today's problem and teaches nothing.
- **Think aloud.** When you do demonstrate, narrate your reasoning: how you search, why you open that file, what you are ruling out. That process is the real lesson.
- **Set a goal and a time box.** "In 60 minutes, find why the job retries forever and write a failing test." End with a short written summary of what was learned and what is next, so it outlasts the call.
- **Remote pairing works.** Shared editor or screen share, cameras optional, regular breaks, and explicit role switches. Keep sessions short; one to two hours is plenty.

### 3. Kind, specific feedback
- **Review the code, not the person.** "This query runs once per line item" not "you wrote an N+1".
- **Explain why, and propose what.** "Because this runs inside checkout, a timeout here blocks the buyer. Could we move the webhook to a job?" is actionable; "move this" is not.
- **Label your comments.** Prefixes such as `blocking:`, `suggestion:`, `question:`, `nit:` and `praise:` tell the author what must change and what is optional (conventions vary; be consistent).
- **Ask real questions.** "What happens if this job runs twice?" often teaches more than stating the answer, as long as it is a genuine question rather than a riddle.
- **Praise specifically.** "The cursor-based backfill with throttling is exactly right" reinforces good patterns.
- **Move long threads to a call.** After two back-and-forths, talk synchronously, then write the outcome in the PR.

### Review checklist
Problem and approach; component boundaries; deploy and rollback safety; data and job safety; performance at scale; observability; tests; labelled, kind, specific comments; response time.

## Analogy
A design-level review is an editor reading a draft article: first "is this the right story and structure?", then "are the facts right?", and only last "fix this comma". An editor who starts with commas wastes everyone's time if the story needs rewriting. Pairing is the editor sitting beside the writer for an hour, asking questions while the writer types.

What it does NOT cover: an article is published once; code is deployed continuously and has to keep working while it changes, so reviewers must also judge rollout and rollback, which editors never do.

## Worked Example
PR: "Send order data to the merchant's ERP app when an order is paid" (180 lines). Review summary and comments:

```text
Summary
  Thanks, this solves a real ask and the tests for the payload shape are clear. One design concern
  before details: the HTTP call to the ERP runs inside the payment-confirmed callback, so ERP
  slowness would slow checkout completion. Suggest moving it to a background job; happy to pair on it.

blocking: (orders/payment_callbacks.rb:42) This call is synchronous inside checkout. A 10 s ERP
          timeout means a 10 s wait for the buyer. Could we enqueue a job with the order id instead?
blocking: (sync_job.rb:18) If the job retries after a timeout, the ERP gets the order twice. Could we
          send an idempotency key such as "order_paid:#{order.id}" and record that we sent it?
question: (sync_job.rb:9) What should happen if the order was deleted before the job runs?
suggestion: (payload.rb:30) Loading line_items.each { product } will N+1 on large orders; includes(:product)?
nit:      (payload.rb:12) `data` -> `erp_payload` would make the intent clearer.
praise:   (payload_test.rb) Testing the empty-discount case caught a real edge; nice.
```

The author replies that they had not considered retries. You pair for 45 minutes with them driving: they write a failing test that runs the job twice, add the key, and the test passes. Your follow-up comment summarises the pattern so others reading the PR learn it too.

## Common Misconceptions
- "More comments means a better review." A few high-impact comments, clearly labelled, are better than many nits.
- "Kindness means not blocking." You can block clearly and kindly; vague approval of risky code is not kind to merchants or the author.
- "Pairing means I write the code while they watch." The learner drives; you ask questions.
- "Design feedback belongs in the design doc, not the PR." Ideally yes, but if a design problem reaches review, say so early and offer help.
- "Style comments are harmless." They bury important ones and wear people down; automate style with linters.

## Socratic Check
1. A PR is 1,600 lines and mixes a refactor with a behaviour change on the checkout path. What is your first review comment?
<details><summary>Answer</summary>A summary comment asking to split it, with a concrete proposal: a pure refactor PR (no behaviour change, easy to verify), then the behaviour change behind a flag with its tests, possibly a separate migration PR. Explain why: the checkout path needs careful review and safe rollback, which a mixed 1,600-line diff prevents. Offer to pair on the split.</details>

2. A newer developer has been stuck for a day on a failing job and asks for help. How do you run the next hour?
<details><summary>Answer</summary>Agree a goal and a time box (for example, find the cause and write a failing test). They drive; you ask questions about what they have tried, where the value comes from, and what they would check next, and you think aloud when you suggest a technique (reading the trace, running the job twice locally). End with a written summary of the cause, the next steps and the technique learned.</details>

---

## Quick Summary
- Review the problem and approach first, then boundaries, safety, operability, tests, and only then readability.
- Ask deployability questions: alone, alongside old code, behind a flag, rollback, large shops, peak load.
- Pair to unblock with the learner driving, a goal, a time box and a written summary.
- Feedback is about the code, explains why, proposes what, and is labelled by importance.
- Fast, kind, specific reviews are a core senior behaviour in a remote, continuously deploying team.

## Next Steps
- Practise: `/learn:practice Code Review & Pairing`
- Quiz: `/learn:quiz Code Review & Pairing`
