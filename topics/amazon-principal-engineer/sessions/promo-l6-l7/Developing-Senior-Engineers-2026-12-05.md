# Developing Senior Engineers — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L6 → L7: Principal SDE, Org-Wide Direction → Developing Senior Engineers
> **Level:** advanced

---

## Positioning
At L6 you mentor L4 and L5 engineers: teaching design, code quality and operational habits, often by reviewing their work closely. At L7 your mentees are L6 senior engineers who are already strong technically, and the goal changes: you are building the organization's bench of people who can lead ambiguous, cross-team work without you. Amazon's publicly published Principal Engineering Tenets include "Learn, educate, and advocate", and the role is widely described as multiplying others rather than being the smartest person in the room. Success is measured by how many hard problems get solved well when you are not involved.

## Core Mechanism

### 1. Mentoring L6s: from answers to judgment
- **Diagnose the gap first.** Senior engineers rarely lack technical skill. Typical gaps toward L7 are: framing ambiguous problems, writing for executive and cross-org audiences, influencing without authority, choosing what not to do, and thinking in multi-year horizons.
- **Ask, don't tell.** For a strong engineer, your answer short-circuits their growth. Questions such as "What would make this a one-way door?", "Who will object, and why might they be right?", "What would you cut if you had half the time?" build judgment they keep.
- **Review thinking, not only artifacts.** Read their design doc for the reasoning: are the tenets real, are alternatives fair, is risk explicit? Give a small number of high-leverage comments rather than fifty edits.
- **Give specific, timely feedback.** "In the review, you defended the design before understanding the storage team's concern; next time restate their concern first" is actionable; "be more influential" is not.
- **Make your own reasoning visible.** Let mentees shadow your conversations, read your drafts, and hear why you changed your mind.

### 2. Delegating ownership
- **Delegate problems, not tasks.** "Own reducing cross-region failover time for the order platform" grows a leader; "implement the health-check change I designed" does not.
- **Match the problem to a stretch.** Big enough to be uncomfortable, bounded enough that failure is survivable. Two-way-door problems are ideal first stretches.
- **Set the frame, then step back.** Agree on the outcome, constraints, decision rights and check-in cadence up front. Then resist taking it back at the first wobble.
- **Back them in public, coach in private.** In meetings, defer to them as the owner; give your corrections one-to-one. If you override them publicly, you take the ownership back.
- **Give them the credit and the visibility.** They present the result to leadership; you are in the audience.
- **Know when to intervene.** Step in for one-way doors going wrong, customer impact, or a mentee who is stuck and asks for help, not for choices that are merely different from yours.

### 3. Growing the bench
- **Map the bench.** For each critical system or org-wide area, who could lead it today, who could in 12 months, and who is missing? Single points of failure in people are as dangerous as in systems.
- **Create stretch roles deliberately.** Rotate design-review chairs, incident commanders, strategy-doc authors and cross-team project leads among L6s.
- **Spread your sponsorship.** Bring mentees into rooms where they would not otherwise be; recommend them for visible problems; give specific feedback to their managers for promotion cases.
- **Scale beyond one-to-one.** Design review forums where you narrate your reasoning, written examples of strong docs, office hours, and peer-mentoring circles among L6s reach more people than individual mentoring alone.
- **Measure it.** Number of L6s leading cross-team efforts, design reviews run without you, promotions to L7, and whether critical areas have at least two capable leaders.

### Mentoring checklist
Named gap per mentee; one delegated problem with clear outcome and decision rights; regular one-to-one with specific feedback; a visibility opportunity this quarter; bench map updated; at least one scaled mechanism (review forum, office hours, doc examples).

## Analogy
Developing senior engineers is like a head coach developing assistant coaches rather than coaching every player personally. The aim is a staff that can run its own practices and make game-time calls, while the head coach shapes the system, watches film with them and steps in only when the game is at stake.

What it does NOT cover: coaching staffs have a clear hierarchy; principal engineers usually have no formal authority over their mentees, so influence and trust do the work that rank does in sport.

## Worked Example
A principal's one-to-one plan for an L6 engineer aiming at L7:

```text
Mentee: L6, strong designer, owns the inventory service.
Gap (agreed with mentee and their manager):
  - Frames problems narrowly as "my service"; rarely writes for org audience.
  - Escalates cross-team disagreements instead of resolving them.
Delegated problem (2 quarters):
  Own "inventory accuracy across fulfilment, catalog and inventory teams".
  Outcome: oversell rate < 0.1% at peak. Decision rights: mentee chooses
  approach; principal reviews one-way doors (data model, public events).
Cadence: weekly 30 min one-to-one; principal reads drafts within 48h.
Coaching moves:
  - Before the cross-team review: "List each team's strongest objection
    and what would change your mind."
  - After the review: private feedback on two specific moments.
Visibility: mentee presents the strategy narrative at the quarterly
  business review; principal attends, does not present.
Intervene only if: customer impact, one-way door at risk, or mentee asks.
Signals of progress: partner teams bring problems to mentee directly;
  mentee resolves a disagreement without escalation.
```

## Common Misconceptions
- "Senior engineers don't need mentoring." They need different mentoring: judgment, influence and scope rather than technique.
- "Mentoring means answering questions." For strong engineers, good questions and specific feedback grow more than answers do.
- "Delegating means I'm less accountable." You stay accountable for the outcome; you transfer ownership of the approach.
- "If they do it differently from me, I should step in." Different is not wrong; intervene for real risk.
- "The bench grows by itself." Without deliberate stretch roles and sponsorship, the same few people lead everything.

## Socratic Check
1. An L6 you delegated a project to is choosing an approach you think is 20% less efficient but workable. A partner team asks you, in a meeting, which approach to use. What do you do?
<details><summary>Answer</summary>Defer to the owner in the meeting ("This is their call; they've thought about it more than I have"). If you still have concerns, raise them privately as questions. Overriding them publicly on a workable, reversible choice takes back ownership and teaches the org to bypass them.</details>

2. Your org has three critical systems, and for two of them you are the only person who has led a major redesign. What is the risk and what do you do this year?
<details><summary>Answer</summary>You are a single point of failure and a bottleneck; the org cannot scale or survive your absence. Map the bench, pick L6s with the closest fit, give each a bounded redesign or strategy doc to own with you as reviewer, rotate them into design-review chair and incident-lead roles, and sponsor them visibly. Measure success by those systems having at least two capable leaders.</details>

---

## Quick Summary
- Mentoring L6s targets judgment, influence and scope, using questions and specific feedback rather than answers.
- Delegate problems with clear outcomes and decision rights; back the owner in public, coach in private.
- Intervene only for real risk: one-way doors, customer impact, or when asked.
- Grow the bench deliberately with stretch roles, sponsorship and scaled mentoring forums.
- Your success is measured by the hard problems solved well without you.

## Next Steps
- Practise: `/learn:practice Developing Senior Engineers`
- Quiz: `/learn:quiz Developing Senior Engineers`
