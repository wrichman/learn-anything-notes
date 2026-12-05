# Writing Six-Page Narratives — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L5 → L6: SDE III, Senior Engineer → Writing Six-Page Narratives
> **Level:** intermediate

---

## Positioning
At L5 you write design docs that your team and a senior engineer review. At L6 you are expected to write narratives that move decisions beyond your team: a proposal to change an architecture across several teams, a plan for the next year of a service, or a case for investing in reliability over features. Amazon is widely known for replacing slide decks with written narratives in decision meetings, commonly capped at six pages, read silently at the start of the meeting. The L6 bar is a memo that a director can read in twenty minutes and then make a decision from.

## Core Mechanism

### 1. Memo structure
- **Lead with the purpose and the ask.** The first paragraph says why the reader is here and what decision or feedback you want. Readers should never reach page four wondering what the memo is for.
- **A common skeleton for a decision narrative:** introduction and ask; context (what the reader must know, no more); the problem or opportunity with evidence; tenets; options considered with tradeoffs; recommendation and plan (milestones, cost, risks); what you need from the reader. Details, data tables and FAQs go in an appendix that does not count towards the page limit.
- **The page limit is a forcing function.** Six pages for major decisions, one or two for smaller ones. The constraint forces you to decide what matters; it is a maximum, not a target.
- **Narrative, not bullets.** Full sentences and paragraphs force you to state the relationship between ideas ("because", "therefore", "unless"). Bullet lists let weak reasoning hide between lines. Tables are fine for data.
- **Write for a smart reader without your context.** Define acronyms, avoid team jargon, and assume the reader has not been in your meetings.

### 2. Data over adjectives
- **Replace adjectives with numbers.** "Significant latency improvement" becomes "p99 drops from 840 ms to 210 ms for the 12% of requests with more than 50 line items". "Many customers" becomes "about 3,100 customers per week, 0.4% of active accounts".
- **Give every number its context.** Compared with what? Over what period? Measured how? A trend, a baseline or a target turns a number into an argument.
- **Use weasel-word detection.** Words such as "significantly", "nearly all", "very", "should", "soon" usually signal missing data. Find them and either quantify or delete them.
- **Show the bad news too.** Include data that cuts against your recommendation and explain why you still hold it. Readers trust memos that steelman the alternative.
- **Answer "so what?"** After each data point, the next sentence should say what it means for the decision.

### 3. Reading-room reviews
- **Silent reading first.** The meeting starts with everyone reading the memo, commonly for the first 15 to 30 minutes, often while writing comments in the margin. This guarantees everyone has the same context and that the author does not perform the content.
- **The author's job in the room is to listen and answer.** Do not present the memo again. Take notes, answer questions directly with data, say "I don't know; I will follow up by Friday" when true.
- **Discussion goes where the readers' questions go.** Often the most senior person speaks last to avoid anchoring the room. Expect questions about assumptions, data sources and what you are not doing.
- **Close with decisions and owners.** Before leaving, state the decision, open questions, owners and dates; send them in writing afterwards and update the memo.
- **Pre-read with a trusted reviewer.** Have one or two peers read a draft cold and tell you where they got lost or unconvinced. This catches more than any self-edit.

## Analogy
A six-page narrative is a legal brief rather than a closing argument. The judge reads the brief before hearing anyone, so the case must stand on its written logic and evidence, not on the lawyer's charisma. The hearing is for the judge's questions.

What it does NOT cover: a brief argues one side against an opponent. A good narrative is closer to an honest analysis that presents the strongest alternative fairly, because the readers are trying to make the best decision, not to pick a winner.

## Worked Example
Revising one paragraph of a narrative proposing to retire a legacy batch pipeline.

```text
BEFORE
  The legacy pipeline is very unreliable and causes a lot of operational pain. Migrating to
  the streaming platform would significantly improve freshness and should reduce costs. Most
  teams are supportive.

AFTER
  The legacy batch pipeline failed 14 times in the last 6 months (vs 2 failures on the streaming
  platform at 3x the volume), and accounted for 38% of our team's high-severity pages. Each failure
  delays seller inventory updates by 6-18 hours. Migrating moves update freshness from a 24-hour
  batch to under 5 minutes at p95. We estimate a 22% reduction in compute cost after a one-time
  migration cost of ~9 engineer-months (Appendix B). Four of the six consuming teams have reviewed
  the plan; two (Search, Pricing) have open concerns about event ordering, addressed in FAQ 3.
```

The second version is longer per sentence but shorter overall in the memo, because it removes the need for a later paragraph of justification.

## Common Misconceptions
- "Six pages means write six pages." It is a maximum; shorter memos that answer the question are better.
- "Bullets are clearer." For reasoning, prose exposes gaps that bullets hide; use tables for data, prose for argument.
- "The meeting is my chance to present." The memo presents; the meeting is for readers' questions.
- "Including weaknesses undermines the proposal." Addressing them openly increases trust and pre-empts the questions.
- "Appendices can hold the argument." The main pages must stand alone; appendices hold supporting detail.

## Socratic Check
1. A reader comments "so what?" next to the sentence "Our service handled 2.1 billion requests last quarter." How do you fix it?
<details><summary>Answer</summary>Connect the number to the decision: give a comparison and implication, e.g. "2.1 billion requests last quarter, up 70% year on year, which puts us within 15% of the current database's write limit by Q3; this is why we propose re-partitioning now." If the number does not support the decision, delete it.</details>

2. Twenty minutes into the reading session, the most senior reader asks a question your memo answers on page 3. What do you do?
<details><summary>Answer</summary>Answer briefly and directly, then point to page 3, and note it as feedback that the point was not prominent enough (maybe it belongs earlier). Do not re-present the section. Afterwards, revise the memo so the answer is easier to find.</details>

---

## Quick Summary
- Lead with purpose and ask; follow a clear skeleton; keep supporting detail in appendices.
- The page limit forces prioritisation; prose exposes reasoning that bullets hide.
- Replace adjectives with numbers that have context, and say "so what".
- Show data against your recommendation and the strongest alternative.
- Reading-room reviews: silent reading, then questions; the author listens, answers and records decisions.

## Next Steps
- Practise: `/learn:practice Writing Six-Page Narratives`
- Quiz: `/learn:quiz Writing Six-Page Narratives`
