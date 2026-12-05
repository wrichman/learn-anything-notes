# Developing Senior Engineers — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 64 → 65: Principal SDE, Setting Direction → Developing Senior Engineers
> **Level:** intermediate

---

## Positioning
At 65 your impact is expected to scale through other people, especially the 62-64 engineers who will lead the pieces of your strategy. Growing them into the next generation of technical leaders is part of the principal role and a recurring theme in how principal impact is described in Connects.

## Core Mechanism

### Mentoring, coaching and sponsorship are different
- **Mentoring**: sharing your experience and advice ("here's how I'd approach this design review").
- **Coaching**: asking questions so they find the answer themselves; builds judgment.
- **Sponsorship**: using your own credibility and access on their behalf: putting their name forward for high-visibility work, advocating for them in calibration and promotion discussions, and giving them airtime with leaders.

Senior engineers usually have enough mentors. What they lack is sponsorship: someone senior who creates opportunities and says their name in rooms they are not in.

### How to sponsor well
- **Match stretch to readiness.** Hand them a problem one level up in scope (e.g. a 63 leads a cross-team design, not just a component).
- **Make the opportunity visible.** Let them present the design to the architecture review or the LT, not you presenting their work.
- **Advocate with evidence.** Give their manager specific, written examples of impact for Connects and promotion discussions: what they did, the scope, the outcome, and how it compares to the next level's expectations.
- **Absorb some risk.** Be the safety net if the stretch goes wrong, and say publicly that you backed the call.
- **Sponsor broadly.** Check whether you are only sponsoring people who remind you of yourself; deliberately look across the whole team.

### Delegating ownership
Delegate outcomes, not tasks. "Own the migration of tenants to cells, including the plan, risks and partner communication" rather than "write the migration script".
A practical model is levels of delegation:
1. Do what I say.
2. Investigate and report back; I decide.
3. Recommend; I decide.
4. Decide and tell me.
5. Decide; tell me only if something goes wrong.

Say explicitly which level you are using, and move people up as they demonstrate judgment. Most principals under-delegate on ownership and over-delegate on unclear tasks.

To delegate without abdicating:
- Agree on **outcome, constraints and non-negotiables** (SLO, security posture, deadline) up front.
- Set **check-in points** tied to risk, not a fixed schedule; review the design and the rollout plan, not every PR.
- **Resist taking it back.** If you rewrite their design, you have taught them that ownership is temporary. Ask questions instead; let them make recoverable mistakes.
- **Give credit publicly, take blame privately.**

### Growing judgment
- Pull them into the decisions you make: share your reasoning in writing, include them in review prep.
- Run "pre-mortems" together on their designs.
- Give specific, timely feedback using situation-behavior-impact.
- Help them build their own network: introduce them to partner architects.

## Analogy
Developing senior engineers is like a lead climber setting anchors for others. You go up first, place protection, and then let the next climber lead the following pitch while you belay. If you keep leading every pitch, the team never climbs higher than you can alone.

What it does not cover: climbing roles are explicit and the route is visible. In an org, the stretch opportunities must be created or negotiated, and sponsorship happens in rooms the person never sees.

## Worked Example
You are leading the cell-migration strategy and have a strong 63, who is technically excellent but has not yet led across teams.

**Delegation note (sent after a 1:1)**
```
Ownership: You own the "migrate top 5 tenants to cells" workstream end to end:
  plan, sequencing, partner comms, risk register, and go/no-go calls per tenant.
Delegation level: 4 - decide and tell me. Level 3 (recommend, I decide) for anything
  that changes the cell architecture itself.
Non-negotiables: no tenant migration without rollback tested in pre-prod; follow SDP rings.
Check-ins: design review before the first tenant; 15 min after each migration.
Visibility: you present the plan at the org architecture review on Jan 14.
```

**Input to their manager for Connects (sponsorship)**
```
<Name> owned migration of 5 partner tenants across 3 teams (scope beyond own team).
Built the risk register and negotiated sequencing with 3 partner leads; resolved
a schema conflict without escalation. Result: 5/5 migrated with zero customer-impacting
incidents; contention Sev2s for those tenants down substantially. This is the cross-team
leadership expected at the next level.
```

## Common Misconceptions
- **"Mentoring is sponsorship."** Advice is not advocacy; sponsorship spends your credibility on their behalf.
- **"Delegating means handing off and disappearing."** You agree constraints and checkpoints; abdication causes failures that damage both of you.
- **"If they'd do it at 80% of my quality, I should do it myself."** That keeps your scope capped at your own hours, which is exactly what limits principal impact.
- **"Developing people is the manager's job."** Managers own career management; principals grow technical judgment and create technical leadership opportunities.
- **"Sponsoring the obvious star is enough."** Strong sponsors look widely and give stretch work to people who have not yet been noticed.

## Socratic Check
1. Your delegated owner chooses a rollout sequence you think is slightly worse than yours but still safe. What do you do?
<details><summary>Answer</summary>
Share your reasoning as a question or suggestion, and let them decide. It is within the agreed constraints and recoverable, so overriding them costs more (ownership and learning) than the marginal improvement. Intervene only if non-negotiables are at risk.
</details>

2. What makes written input for someone's Connect useful in a calibration discussion?
<details><summary>Answer</summary>
Specifics: scope (how many teams or customers), what they personally did, measurable outcomes, and explicit linkage to the next level's expectations. Vague praise ("great engineer, very helpful") gives the manager nothing to argue with in calibration.
</details>

---

## Quick Summary
- Mentoring advises, coaching asks, sponsorship advocates and creates opportunities.
- Sponsor with stretch scope, visibility with leaders and specific written evidence.
- Delegate outcomes with an explicit delegation level, constraints and risk-based checkpoints.
- Do not take ownership back for recoverable differences of opinion.
- Your scope grows only as fast as the people you develop.

## Next Steps
- Practise: `/learn:practice Developing Senior Engineers`
- Quiz: `/learn:quiz Developing Senior Engineers`
