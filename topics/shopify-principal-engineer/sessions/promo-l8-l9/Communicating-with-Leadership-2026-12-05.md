# Communicating with Leadership — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L8 → L9: Principal Developer, Company-Wide Leverage → Communicating with Leadership
> **Level:** advanced

---

## Positioning
At L8 you communicate mostly with engineering managers and directors who share your technical context. At L9 your audience includes VPs, the CTO and leaders outside engineering who have minutes, not hours, and who must weigh your topic against everything else in the company. The skill shifts from explaining the technology to framing a decision: what is at stake for merchants and the business, what the options cost, how confident you are, and what you need from them. A principal who cannot do this either goes unheard or gets decisions made without their input.

## Core Mechanism

### 1. One-page summaries
- **Bottom line up front.** Open with the decision or ask and your recommendation in one or two sentences: "Recommend we pause the new search backend for two quarters and fix indexing reliability first. Need: approval to move four developers from feature work." Everything else supports this.
- **Situation, complication, resolution.** A compact structure: what is true now, what changed or is at risk, what you propose. Keep each to a few sentences.
- **Translate into outcomes leaders own.** Merchant impact (failed checkouts, slower admin, time to launch), revenue or cost, risk exposure, and people's time. Replace "p99 regressed 300 ms" with "checkout is about 300 ms slower for the busiest shops, which tends to reduce conversion; peak season is in eight weeks."
- **Data, with its uncertainty.** Use numbers rather than adjectives, give ranges where you are unsure, and say where the number came from.
- **One page, with an appendix.** The page stands alone for a reader in another time zone reading asynchronously; details, architecture and full analysis go in an appendix or linked document for those who want depth.
- **Make the ask explicit.** Decision, resources, trade-off approval, or awareness only. State the deadline and what happens if no decision is made.

### 2. Presenting trade-offs and risk
- **Real options, side by side.** Usually two to four, including "do nothing" or "continue as is". Compare on the same dimensions: merchant impact, cost, time, risk, reversibility. Avoid the straw-man pattern where only one option is plausible.
- **Recommend, but show your work.** Leaders want your judgment; they also need to see what you gave up so they can disagree with the trade-off rather than with the facts.
- **Risk as likelihood x impact, with mitigations.** For each major risk: how likely, how bad, how you will detect it early, and what you will do. A short risk table is more useful than a paragraph of caveats.
- **Confidence levels.** Say what you know, what you believe and what you are guessing. "High confidence on cost; medium on timeline because the migration tooling is unproven."
- **Bad news early and plainly.** Escalate when a risk changes, not when it lands. Pair the problem with options; do not hide it in a status update.
- **Anticipate questions.** Prepare for "why now", "what if we do nothing", "what's the smallest version", "who else is affected" and "how will we know it's working".

### 3. In the room (or the thread)
- **Respect the time box.** If you have ten minutes, plan for five of content and five of discussion. Leaders often interrupt; let the conversation go to their concern, then return to the ask.
- **Answer the question asked**, directly first, then context. "Yes, with one caveat" beats a three-minute preamble.
- **Close with the decision and next steps**, written down and shared afterwards so the record exists asynchronously.

### One-pager checklist
Ask and recommendation in the first two lines; situation, complication, resolution; merchant and business impact in numbers; options compared on the same dimensions including do nothing; risks with likelihood, impact, detection and mitigation; confidence levels; deadline and consequence of no decision; appendix for depth.

## Analogy
Briefing leadership is like a pilot talking to air traffic control. Controllers do not need the engine schematics; they need your position, your intention, what you need from them, and whether there is an emergency. Clear, standardized, short messages let them make good decisions about many aircraft at once.

What it does NOT cover: air traffic control rarely debates whether you should be flying at all. Leaders may question the goal itself, so you must be ready to argue *why*, not only *how*.

## Worked Example
A principal developer needs leadership to approve pausing feature work to address a growing reliability risk before peak season.

```text
Subject: Decision needed by Fri: fix background job backlog risk before peak season

Ask: Approve moving 4 developers from the Q3 reporting feature to the job
queue reliability work for 6 weeks. Recommendation: Option B.

Situation: Order-related background jobs (emails, webhooks to apps, inventory
sync) run on a shared queue. Normal backlog clears in < 2 min.
Complication: In the last two large flash sales, backlog reached 25-40 min.
Peak-season volume is expected to be 3-4x those sales. At that level we
estimate (medium confidence) multi-hour delays in webhooks that apps use for
fulfilment, which merchants experience as late shipments.

Options                          Merchant risk at peak   Cost                        Reversible
A Do nothing                     High                    0                           -
B Isolate queues by priority +   Low-medium              4 devs x 6 wks;             Yes
  autoscale workers                                      reporting slips 1 quarter
C Add more workers only          Medium (DB contention   infra cost; 1 dev x 2 wks   Yes
                                 limits gains)

Top risks for B
  - Migration bug drops jobs (low likelihood, high impact): dual-enqueue + replay; ship by Oct 15
  - Not done before code freeze (medium): weekly checkpoint; fall back to C by Oct 20

If no decision by Fri: B cannot finish before code freeze; we default to C.
Appendix: load test results, queue architecture, cost detail.
```

The first two lines contain the whole decision; the table lets a leader disagree about the trade-off (delay reporting) rather than the facts.

## Common Misconceptions
- "Leaders want all the technical detail to trust me." They want the conclusion, the trade-off and your confidence; detail goes in the appendix for those who ask.
- "Presenting only one option shows conviction." It hides the trade-off and invites distrust; show real alternatives and recommend one.
- "Hedging every statement is honest." Clear confidence levels are honest; blanket caveats make the message unusable.
- "Wait to escalate until you're sure." Late surprises cost more trust than early, clearly framed uncertainty.
- "A meeting is the communication." The written summary and the recorded decision are what scale across time zones and over time.

## Socratic Check
1. Your one-pager opens with three paragraphs on the history of the system before the recommendation. Why is that a problem, and how do you fix it?
<details><summary>Answer</summary>Leaders may stop reading before reaching the ask, or read it without knowing what to evaluate. Move the ask and recommendation into the first two lines, compress the history into one sentence of situation, and push the rest into an appendix.</details>

2. A VP asks "what happens if we do nothing?" and your plan didn't consider it. What should you have prepared?
<details><summary>Answer</summary>A "do nothing" option compared on the same dimensions: merchant impact, cost, risk likelihood and impact over a stated horizon. It is the baseline against which every other option is judged, and sometimes it is the right answer.</details>

---

## Quick Summary
- Put the ask and recommendation first; use situation, complication, resolution.
- Translate technical facts into merchant, business and risk outcomes with numbers and confidence levels.
- Present real options including do nothing, compared on the same dimensions, and recommend one.
- Describe risks with likelihood, impact, detection and mitigation; escalate early.
- Keep it to one page that stands alone asynchronously, and close with a written decision.

## Next Steps
- Practise: `/learn:practice Communicating with Leadership`
- Quiz: `/learn:quiz Communicating with Leadership`
