# Interviewing & Raising the Bar — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L5 → L6: SDE III, Senior Engineer → Interviewing & Raising the Bar
> **Level:** intermediate

---

## Positioning
At L5 you are a reliable interviewer: you run your assigned slot, ask a reasonable question and vote. At L6 you are expected to be a calibrated interviewer whose written feedback other people can make a decision from, who can assess a candidate against the next level (including L5 and L6 hires), and who protects the hiring bar when the room is leaning toward "good enough". The question shifts from "did they solve my problem?" to "is this person better than half of the people currently in the role, and what is the evidence?" Amazon publicly describes that last framing as the goal of raising the bar with every hire.

## Core Mechanism

### 1. The loop and what each interviewer owns
- **A loop is a set of independent assessments.** Commonly described: each interviewer is assigned one or two Leadership Principles (LPs) plus a technical competency (coding, system design, problem solving), so that together the loop covers the bar without duplication.
- **Independence matters.** Interviewers typically write and submit feedback before seeing others' feedback or discussing the candidate. This limits anchoring and groupthink.
- **The Bar Raiser.** Amazon publicly describes a Bar Raiser program: a trained interviewer from outside the hiring team who participates in the loop, coaches interviewers, leads the debrief and is accountable for the bar, with the ability to block a hire. As an L6 you may be trained as one; even if not, you are expected to interview as if your vote matters equally.

### 2. Behavioral interviewing that produces evidence
- **Ask about real past behavior, not hypotheticals.** "Tell me about a time you…" beats "what would you do if…" because past behavior is the best available predictor and is harder to rehearse into a generic answer.
- **Use STAR to structure, then probe past it.** Situation, Task, Action, Result is the scaffold. The signal is in the follow-ups: "What did *you* do versus the team?", "What data did you have?", "What would you do differently?", "What happened six months later?"
- **Dig until you hit specifics or a wall.** A strong answer survives three levels of "why" and "how". A rehearsed answer falls back to "we" and adjectives.
- **Map to the principle, not to a keyword.** "Dive Deep" evidence is a candidate who knew the p99 and the dashboard, not one who says "I like to dive deep".
- **Calibrate to level.** For an L6 candidate, scope (multi-team, ambiguous problems, influencing without authority) is part of the bar. An excellent L5-scope story is not evidence of L6.

### 3. Writing feedback a debrief can use
- **Lead with the vote and the level**, then the evidence. Typical votes are Strong Hire / Hire / No Hire / Strong No Hire; avoid "inclined" votes that push the decision onto others.
- **Evidence, not adjectives.** Quote or closely paraphrase what the candidate said and did. "Seemed smart" is useless; "identified that the retry storm came from the client SDK's default of 3 retries with no jitter, and changed it to exponential backoff with jitter" is decision-grade.
- **Separate observation from inference.** "Did not mention testing until prompted" is an observation; "doesn't care about quality" is an inference you must justify or drop.
- **Record both strengths and concerns per competency**, and say what you did not get signal on.
- **Write it the same day.** Memory degrades within hours and fills gaps with impressions.

### 4. Holding the bar in the debrief
- **The decision is not a vote count.** It is a judgment about whether the evidence shows the candidate raises the bar. One strong, well-evidenced concern can outweigh several weakly supported "Hire" votes.
- **Change your vote only on new evidence**, not on social pressure, and say what changed your mind.
- **Watch for bias patterns**: similarity bias ("reminds me of me"), halo from one great answer, harshness on an accent or nervousness, and pedigree.
- **Urgency is not a reason to lower the bar.** A bad hire costs more than an open role.

### Interviewer checklist
Know your assigned LPs and competency; prepare two behavioral questions and follow-ups; take verbatim notes; leave time for candidate questions; submit written feedback independently, same day, with a clear vote and level.

## Analogy
An interview loop is a panel of independent lab tests rather than one doctor's opinion. Each test measures one thing, results are recorded before anyone compares notes, and a specialist (the Bar Raiser) reads the whole panel to make the call.

What it does NOT cover: lab tests are repeatable and objective; an interview is a small, noisy sample of human behavior, which is why evidence quality and calibration matter so much.

## Worked Example
You interviewed an L6 candidate for "Earn Trust" and "Ownership" plus system design. Weak versus decision-grade feedback:

```text
WEAK
  Vote: Inclined Hire. Great communicator, very senior, strong ownership.
  Design was good. Would be a nice addition to the team.

DECISION-GRADE
  Vote: Hire at L6.
  Ownership (strong): Described owning a payments migration across 3 teams.
    Personally wrote the cutover runbook, ran 2 dry runs, set the rollback
    criteria (error rate > 0.5% for 5 min). When a partner team slipped,
    proposed and built a shim so the cutover was not blocked.
  Earn Trust (mixed): When asked about a disagreement with a peer, the story
    ended with escalation to the manager after one conversation. Probed twice;
    no example of resolving it directly. Concern, not disqualifying.
  System design (meets L6): Sized the queue from peak rate, chose idempotency
    keys for retries unprompted. Did not address multi-region until asked,
    then gave a reasonable active-passive answer.
  No signal on: Mentoring / hiring.
```

The second version lets a debrief weigh the Earn Trust concern against strong ownership evidence without having been in the room.

## Common Misconceptions
- "The best interviewers have the hardest questions." The best interviewers get the most signal; a puzzle the candidate either knows or doesn't produces little.
- "Culture fit means people like us." The bar is the principles and the level, not shared background or style.
- "If I'm unsure, I'll vote Hire and let others decide." Uncalibrated votes dilute the debrief; state what you saw and what you did not.
- "We need someone now, so a borderline hire is fine." Publicly described Amazon practice explicitly treats each hire as raising or lowering the bar; urgency does not change that.
- "Behavioral questions are soft." Probed well, they are the most predictive part of the loop.

## Socratic Check
1. A candidate tells a strong story, but every sentence uses "we". How do you get signal, and what do you write if you can't?
<details><summary>Answer</summary>Ask directly: "What was your specific part?", "Which decision did you make yourself?", "If you had been out that month, what would not have happened?" If after probing you still cannot separate their contribution, write that explicitly: "Could not isolate individual contribution after three probes" as a concern on Ownership, rather than crediting the team's result to them.</details>

2. In the debrief, four interviewers vote Hire with short, adjective-heavy feedback; you vote No Hire with specific evidence of a Dive Deep gap at the target level. Others push you to change. What do you do?
<details><summary>Answer</summary>Restate the evidence and ask whether anyone has contrary evidence on that competency. Change your vote only if new evidence appears (for example, another interviewer saw strong Dive Deep with specifics). Otherwise hold the vote and let the Bar Raiser and hiring manager weigh it; the decision is about evidence quality, not majority.</details>

---

## Quick Summary
- Loops are independent assessments, each owning specific LPs and a competency; feedback is written before discussion.
- Behavioral interviewing uses real past events, STAR as scaffold, and deep follow-ups to isolate the candidate's own actions.
- Good feedback leads with a vote and level, then specific evidence, strengths, concerns and gaps in signal.
- The debrief weighs evidence, not vote counts; the Bar Raiser role exists to protect the bar from urgency and bias.
- At L6 you assess scope and level, not just whether the answer was correct.

## Next Steps
- Practise: `/learn:practice Interviewing & Raising the Bar`
- Quiz: `/learn:quiz Interviewing & Raising the Bar`
