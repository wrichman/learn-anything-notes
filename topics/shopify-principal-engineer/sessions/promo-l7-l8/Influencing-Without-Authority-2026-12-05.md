# Influencing Without Authority — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L7 → L8: Senior Staff Developer, Multi-Team Impact → Influencing Without Authority
> **Level:** intermediate

---

## Positioning
At L7 most of your influence works through your own team, where people already know you and share your goals. At L8 you need teams you do not belong to, whose managers set their priorities, to change what they build. You have no reporting line and cannot assign work. The bar shifts from "my team follows my technical lead" to "several teams choose to adopt a direction because it is clearly right, they helped shape it, and they trust the person proposing it." In a remote-first company, much of that trust is earned in writing.

## Core Mechanism

### 1. Building coalitions
- **Map the stakeholders before proposing.** For each affected team: what they own, what they care about (their goals, incidents, roadmap), what the change costs them, and who influences their decisions (tech lead, manager, product lead).
- **Start with their problem, not your solution.** Find the overlap between your goal and theirs: "Your on-call load from webhook retries is the same problem as our peak-season queue isolation." People join coalitions that solve their problems.
- **Pre-wire before the big review.** Share drafts one-on-one with key stakeholders first. Ask what would make them say no, incorporate it, and credit them. No important person should first see the proposal in a large forum.
- **Recruit early adopters.** One team that pilots and vouches for the approach is more persuasive than any argument. Make their adoption easy: pair with them, do part of the work, fix their friction quickly.
- **Find a sponsor when needed.** Some changes need a director or VP to resolve competing priorities. Bring them a clear ask with the coalition already formed, not a conflict to referee.
- **Share credit generously.** Coalitions last when partner teams get visible credit for their part.

### 2. Earning trust through writing
- **Clarity is a form of respect.** A short, well-structured document that states the problem, evidence, options, and ask lets busy people engage on their own schedule, across time zones.
- **Show your reasoning, including the parts against you.** Steelman the alternatives and name the risks of your own proposal. Readers trust authors who acknowledge tradeoffs.
- **Use evidence from the reader's world.** Their incidents, their latency graphs, their merchants' tickets. Generic best practice persuades less than their own data.
- **Be consistently reliable in small things.** Answering questions promptly, following through on what you said you would do, updating docs when decisions change. Trust accumulates from many small, visible actions.
- **Write to help, not to win.** Posts that teach (a well-explained incident review, a clear guide to a tricky API) build a reputation that makes later proposals easier.
- **Admit when you were wrong, in writing.** Publicly updating a recommendation when evidence changes increases rather than decreases credibility.

### 3. Handling resistance
- **Treat objections as information.** Ask "What would need to be true for this to work for your team?" Often the objection reveals a real cost you missed.
- **Lower the cost of saying yes.** Phased adoption, tooling, migration help, or a pilot with an exit.
- **Separate disagreement on goals from disagreement on means.** If teams disagree about goals, escalate to the people who set goals; do not try to win a priorities argument with technical arguments.
- **Know when to stop.** If the coalition does not form, write down why, park it with a trigger, and keep the relationships intact.

### Influence checklist
Stakeholder map; shared problem stated; one-on-one pre-reads; objections incorporated; early adopter; sponsor with a clear ask (if needed); written proposal with evidence and tradeoffs; credit shared; follow-through visible.

## Analogy
Influencing without authority is like organising a neighbourhood project, such as a shared garden. You cannot order neighbours to dig; you find out what each one wants (vegetables, a play area, quiet), design something that gives them a stake, get one or two to start planting, and keep the plan posted where everyone can read it.

What it does NOT cover: neighbours rarely have quarterly roadmaps and managers. In a company, other teams' priorities are set by people you need to involve directly, so the sponsor and leadership alignment steps have no clean garden equivalent.

## Worked Example
A senior staff developer wants four teams to adopt a shared idempotency-key pattern for background jobs after duplicate-processing incidents during peak.

```text
Stakeholder map (excerpt)
  Team       Cares about                     Cost to adopt     Influencer
  Payments   duplicate refunds (2 incidents) ~2 wks            tech lead
  Inventory  on-call noise from retries      ~1 wk             manager
  Shipping   label cost of duplicates        ~3 wks; roadmap   product lead
  Marketing  low; emails dedupe elsewhere    ~1 wk             tech lead

Sequence
  wk 1  1:1 pre-reads with Payments and Inventory tech leads; ask for objections
        -> Payments: "need key retention > 7 days" -> added to proposal, credited
  wk 2  Pilot with Inventory (we pair; 3 jobs converted); measure duplicate rate
  wk 3  Publish RFC with pilot data, alternatives, Payments' requirement
  wk 4  Shipping: roadmap conflict -> ask directors for a 2-week slot after peak,
        offering to do half the migration ourselves
  wk 5  Marketing: low value for them -> not required; revisit if they add
        payment-adjacent jobs

Writing excerpt (RFC summary)
  "Inventory's pilot cut duplicate job executions from ~1,200/day to 0 with
   no measurable latency change. Payments shaped the retention requirement.
   We ask Shipping and Payments to adopt by end of Q1; we will pair on the
   first three jobs for each team."
```

Note that Marketing is explicitly not pushed: influence includes choosing where not to spend it.

## Common Misconceptions
- "Strong technical arguments are enough." People adopt changes that solve their problems, proposed by people they trust.
- "Escalating early is efficient." Escalating before building a coalition turns a proposal into a conflict and spends trust.
- "Pre-wiring is politics." It is respect: it lets people raise concerns privately and improves the proposal before the public review.
- "Admitting a mistake weakens your position." Visible corrections build credibility for future proposals.
- "Every team must adopt." Influence is finite; focus on teams where the value is real and say so explicitly for the rest.

## Socratic Check
1. A team lead publicly objects to your proposal in a large review, surprising you. What went wrong, and what do you do now?
<details><summary>Answer</summary>Pre-wiring was missed: an important stakeholder first saw the proposal in a large forum. Now, acknowledge the objection respectfully, avoid arguing it out publicly, and follow up one-on-one to understand the underlying cost or concern. Incorporate what is valid, credit them, and update the written proposal so everyone sees how the concern was addressed.</details>

2. Two teams agree the problem is real but disagree about whether it should be fixed this quarter. Should you keep arguing the technical merits?
<details><summary>Answer</summary>No. This is a disagreement about priorities (goals and timing), not about the technical approach. Quantify the cost of delay, lower the cost of adoption where you can, and bring a clear, coalition-backed ask to the people who set those teams' priorities, accepting their decision.</details>

---

## Quick Summary
- Map stakeholders and start from the problems they already have.
- Pre-wire with key people one-on-one, incorporate objections, and share credit.
- Recruit an early adopter and use their results as evidence; find a sponsor only with a clear ask.
- Earn trust through clear, honest writing that shows tradeoffs, uses the reader's data, and follows through.
- Treat resistance as information; separate goal disagreements from technical ones; know where not to push.

## Next Steps
- Practise: `/learn:practice Influencing Without Authority`
- Quiz: `/learn:quiz Influencing Without Authority`
