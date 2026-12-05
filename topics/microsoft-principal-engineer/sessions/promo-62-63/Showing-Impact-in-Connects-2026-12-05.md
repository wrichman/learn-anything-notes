# Showing Impact in Connects — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 62 → 63: Senior SDE, Leading Projects → Showing Impact in Connects
> **Level:** intermediate

---

## Positioning
Promotion to 63 is decided by a manager and calibration group who mostly see your work through your Connects, your manager's narrative and peer perspectives. At this level the question shifts from "did you deliver your items?" to "what changed because of you, including through other people?", so learning to evidence impact is part of the job, not self-promotion.

## Core Mechanism

### How Connects work (typical shape)
- **Connects** are Microsoft's recurring performance conversations (commonly about twice a year), with a written reflection on the past period and priorities for the next. Exact form fields and cadence change over time and by org, so check your current template.
- **Core priorities** are agreed with your manager at the start of the period; your reflection should map back to them. Security has been an explicit expectation in Connects in recent years; show what you did for it, not just that you completed training.
- **Perspectives**: you can request feedback from peers and partners. Ask people who saw specific outcomes, and ask specific questions.
- **Calibration**: managers compare impact across peers at the same level. Your manager has limited time to advocate; a clear, evidence-based Connect makes that easier.

### Microsoft's impact framework: three circles
Impact is typically assessed across three areas:
1. **Individual accomplishments** that contribute to team, business or customer results.
2. **Contributing to the success of others**: mentoring, unblocking, code and design reviews, sharing knowledge, improving team tools and processes.
3. **Results that build on the work, ideas or effort of others**: reusing an existing platform instead of building new, adopting another team's library, partnering across orgs.

At 63 all three matter, and circles 2 and 3 are often what distinguishes a strong Senior case from a strong SDE II one. "I built it all myself" can be a weakness if reuse or delegation was possible.

### Writing impact, not activity
- **Outcome first, then your role, then evidence.** Formula: *[Result with metric] by [what you did, specifically] which [why it mattered to customer/business/team].*
- **Activity vs impact:** "Wrote 42 PRs for the export feature" is activity. "Led a 4-engineer project that shipped bulk export to preview two weeks early; it unblocked migration for two strategic customers and is now used by 30% of preview tenants" is impact.
- **Quantify where honest:** latency, availability, COGS saved, incidents avoided, on-call hours reduced, adoption, engineer-time saved, customers unblocked. If you can't measure, describe the decision your work enabled.
- **Make scope visible:** number of engineers you led, teams you coordinated, services affected. Scope is how calibration distinguishes levels.
- **Name your role precisely:** "I led", "I designed", "I proposed and drove", versus "the team". Credit others by name in circles 2 and 3; that strengthens, not weakens, your case.
- **Include setbacks with learning.** A missed date or incident, owned, with what you changed, reads as maturity.
- **Keep a running brag doc** (weekly notes, links to design docs, PRs, postmortems, Teams praise). Writing a Connect from memory loses most of the evidence.

### Contributing to others' success
Make it concrete and attributable:
- Mentoring: "Mentored an SDE II through their first on-call rotation and design review; they now own the throttling component."
- Reviews: "Reviewed 9 design docs across 3 teams; my comments on partition strategy in the X design avoided a hot-partition issue before launch."
- Leverage: "Wrote the TSG and KQL query pack for our service; on-call TTM for the top alert dropped from ~40 to ~15 minutes."
- Ask the people you helped to mention it in their perspectives.

### Looking forward
State next-period priorities that stretch toward the next level (e.g. leading a larger cross-team effort), and the growth support you want. Agree them explicitly with your manager.

## Analogy
A Connect is like a lawyer's case brief to a judge who has many cases and an hour. The judge (calibration) won't dig through your files; the brief must state the claim, the evidence and why it matters, with exhibits ready.

What it does NOT cover: unlike court, it is not adversarial; your manager is on your side and the "brief" is also a conversation about your growth.

## Worked Example
Draft versus improved Connect bullets for a senior-level engineer.

```text
BEFORE
- Worked on CMK encryption feature.
- Helped new team members.
- Did on-call and fixed bugs.

AFTER
Individual accomplishment
- Led design and delivery of customer-managed-key encryption (4 engineers, 1 quarter). Shipped to GA on
  the committed date with zero Sev2s during rollout; unblocked two regulated-industry customers who had
  paused onboarding. I wrote the design, ran the threat model, and owned the risk register: switching to
  the v1 Key Vault API at our wk4 trigger kept the date when a dependency slipped.

Contributing to others' success
- Mentored an SDE II through the read-path slice (pairing on first PRs, design review prep); they now own
  key rotation and presented it at our org's architecture forum.
- Led the postmortem for the West Europe config incident; drove 4 repair items to completion, including
  config schema validation that has since blocked 3 invalid config pushes.

Building on others' work
- Reused the platform team's ring-rollout pipeline for config changes instead of building our own,
  saving an estimated ~6 engineer-weeks and giving us their health gates for free.

Security
- Completed threat model for CMK; closed 2 SDL findings before GA; added secret-scanning to our repo.

Learning
- Underestimated the security review queue in Q1 planning (lost ~2 weeks); I now submit threat models in
  week 2 of any project and added this to our kickoff template.
```

## Common Misconceptions
- "My manager knows what I did." Managers see a fraction of your work and must defend it to others; give them the evidence.
- "Listing everything shows I worked hard." Volume dilutes impact; lead with the 3-5 outcomes that matter most.
- "Crediting others weakens my case." Contributing to and building on others' work are explicit parts of impact.
- "Only metrics count." Metrics help, but decisions enabled, risks avoided and scope matter too; don't invent precision.
- "Connects are a once-a-semester writing task." The evidence is gathered continuously; the writing is the easy part if you kept notes.

## Socratic Check
1. You spent most of the period helping two other teams adopt your library and ship your feature less than you planned. How do you represent this?
<details><summary>Answer</summary>Frame it under contributing to others' success and building on others' work: which teams adopted it, what it enabled for them (time saved, features shipped, incidents avoided), and why you chose it over your own items (ideally agreed with your manager). Get perspectives from those teams. Be candid about the deferred work and its rationale.</details>

2. Rewrite "Improved latency of the API" as an impact statement.
<details><summary>Answer</summary>Something like: "Cut p99 latency of GetJob from 220 ms to 70 ms by redesigning the partition key and adding a read cache, bringing the API within its SLO for the first time and removing the main reason two enterprise customers had escalated." It states a metric, your specific action and why it mattered.</details>

---

## Quick Summary
- Connects are evaluated on impact, mapped to agreed core priorities, and calibrated against peers.
- Impact spans three circles: your results, contributing to others' success, and building on others' work.
- Write outcome, your specific role, evidence and why it mattered; show scope and name others.
- Keep a running brag doc and ask for specific perspectives.
- Own setbacks with what you changed; set forward priorities that stretch toward the next level.

## Next Steps
- Practise: `/learn:practice Showing Impact in Connects`
- Quiz: `/learn:quiz Showing Impact in Connects`
