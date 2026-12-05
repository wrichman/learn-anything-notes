# Growing Other Developers — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L6 → L7: Staff Developer, Technical Leadership → Growing Other Developers
> **Level:** intermediate

---

## Positioning
At L6 you help teammates through good code reviews and pairing when someone is stuck. At L7 growing others becomes part of how your impact is measured: the team should get more capable because you are on it, and the hardest work should not depend on you alone. The bar shifts from "I unblock people" to "I deliberately create stretch opportunities, support people through them, and measure whether they grew", even when that means the work goes slower than if you did it yourself.

## Core Mechanism

### 1. Mentoring with intent
- **Start with goals the mentee owns.** Ask what they want to be able to do in six to twelve months: lead a project, own on-call for a component, design for peak-season scale, write proposals. Tie it to the expectations of the next level so it is concrete.
- **Match the mode to the need.** *Teaching* (explain a concept), *coaching* (ask questions so they reach the answer), *advising* (share what you would do and why), *sponsoring* (put their name forward for opportunities). Senior developers default to teaching; staff developers use more coaching and sponsoring.
- **Ask before you tell.** "What options do you see? What would you try first? What worries you about it?" Questions build judgement; answers build dependence.
- **Give specific, timely feedback.** Describe the situation, the behaviour and the impact: "In Tuesday's RFC review, you resolved every thread in writing within a day; the Payments team approved faster because of it." Equally specific for improvement areas.
- **Keep a lightweight record.** Goals, opportunities taken, feedback given, progress observed. It makes growth visible to the mentee and gives their manager concrete evidence.

### 2. Delegating stretch work
- **Choose work at the edge of their ability.** A good stretch assignment is meaningfully harder than their recent work, important enough to matter, and recoverable if it goes wrong. Leading the design of a component change, running a load test, owning a cross-team migration step, or writing the RFC for a feature are typical.
- **Delegate the outcome, not the task list.** "Own reducing checkout job latency below 30 s before peak" grows judgement; "implement these five tickets I wrote" does not.
- **Agree on the support level explicitly.** A simple ladder: *I do, you watch* → *we do together* → *you do, I review* → *you do, I am informed*. State which rung you are on and when you expect to move up.
- **Set check-ins and guardrails up front.** Decision points where they bring options to you, risks that require escalation (data loss, merchant-facing incidents, peak-season changes), and a cadence for updates.
- **Let them own the visibility.** They present the work, write the update, and get the credit. Your role is to be visible in the background: reviewing drafts, asking hard questions privately first.
- **Resist taking it back.** When it gets hard, coach rather than rescue unless the guardrails are hit. Taking it back teaches that ownership is conditional.

### 3. Knowing it worked
- **Look for independent behaviour.** They make good calls without checking with you, other people seek them out, they mentor someone else.
- **Watch your own load.** If you are still the bottleneck for reviews or decisions in that area, delegation has not finished.
- **Close the loop.** Retrospect with the mentee: what they learned, what support helped, what next stretch makes sense.

### Stretch-assignment checklist
Mentee's goal; why this work fits; outcome owned; support rung; decision points; escalation guardrails; check-in cadence; who gets visibility; how you will judge success.

## Analogy
Delegating stretch work is like teaching someone to belay at a climbing wall. You do not climb for them, and you do not let them fall to the ground: you set the anchor (guardrails), stay on the rope at first, then step back as their technique holds.

What it does NOT cover: climbing has a clear top and an obvious fall. Software projects have ambiguous success and slow-moving failures, so explicit check-ins and success criteria matter more than in the analogy.

## Worked Example
A staff developer wants a mid-level developer, who has shipped features well but never led cross-team work, to grow toward Senior.

```text
Stretch assignment: idempotent order-tagging backfill (owner: mid-level dev)

Goal (theirs)      Lead a multi-week project touching another team's component
Outcome owned      Backfill tags for all historical orders with zero duplicate
                   tags and no impact on checkout latency, done before code freeze
Support rung       Weeks 1-2: we do together (design + RFC)
                   Weeks 3-6: you do, I review (implementation, rollout)
Decision points    D1 job design (batching, resumability) - bring 2 options
                   D2 rollout plan and throttle limits - review with DB owners
Escalate if        any merchant-facing error, DB load above agreed threshold,
                   or schedule slips past the pre-peak freeze
Check-ins          30 min weekly; async updates in project channel
Visibility         They write the RFC and the weekly update; they present at
                   the team demo. I comment on drafts privately first.

Retro notes (week 7)
  + Designed resumable batches unprompted; handled DB team review alone
  - Waited 4 days before raising a blocked dependency -> practise earlier escalation
  Next stretch: on-call lead for the component during peak, with me as backup
```

Note how the improvement area becomes the next coaching focus, and the next stretch is chosen from the evidence.

## Common Misconceptions
- "Mentoring means answering questions." Answers solve today's problem; coaching questions build the judgement for tomorrow's.
- "Delegating stretch work slows the team down." It often does in the short term; it is how the team stops depending on one person.
- "Delegation means stepping away entirely." Without agreed support and guardrails, it is abdication, and failures land on the mentee.
- "If it starts going wrong, take it back." Coach first; take it back only if guardrails are hit, and explain why.
- "Giving credit to the mentee hides your contribution." Growing others is itself evidence of staff-level impact.

## Socratic Check
1. A mentee keeps asking you to review every small decision on a project they own. What is happening and how do you respond?
<details><summary>Answer</summary>The support rung is unclear or stuck at "we do together". Make it explicit: name which decisions they should make alone, which need options brought to you, and which require escalation. Then respond to small-decision questions with coaching ("What would you choose and why?") and affirm good calls, so they build confidence to decide independently.</details>

2. You could finish a critical migration step in two days; a developer you are growing would take a week. Peak season is two months away. What do you do?
<details><summary>Answer</summary>If there is enough slack before the freeze and the work is recoverable, delegate it with clear guardrails and check-ins; the extra days buy a second person who can own this area during peak. If the timeline genuinely cannot absorb it, pair on it ("we do together") rather than doing it alone, and choose a different stretch opportunity with more slack.</details>

---

## Quick Summary
- Mentor toward goals the mentee owns, matching teaching, coaching, advising and sponsoring to the need.
- Ask before telling; give specific situation-behaviour-impact feedback.
- Delegate outcomes at the edge of someone's ability, with an explicit support rung, decision points and guardrails.
- Let them own the visibility and credit; resist taking work back.
- Judge success by their independence and your reduced bottleneck, then pick the next stretch.

## Next Steps
- Practise: `/learn:practice Growing Other Developers`
- Quiz: `/learn:quiz Growing Other Developers`
