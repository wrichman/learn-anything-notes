# Managing Cross-Team Dependencies — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 61 → 62: Owning a Component → Managing Cross-Team Dependencies
> **Level:** intermediate

---

## Positioning
A component owner at 62 rarely ships alone: features depend on a platform team's API, another org's SDK release, or a partner's schema change. The promotion signal is that your deliverables land despite dependencies you do not control, because you made the contract explicit and unblocked work through partners rather than escalating late or waiting.

## Core Mechanism

### Contracts and APIs
- **Write the contract down before code.** An OpenAPI/TypeSpec definition, protobuf/IDL, or event schema checked into a repo, plus a short doc covering: operations, error model, idempotency, pagination, limits/quotas, auth model, latency/availability expectations (their SLO, not a hope), and ownership/escalation path (which ICM queue).
- **Version deliberately.** Prefer additive changes (new optional fields, new endpoints). Treat removals, renames, type changes, new required fields and new enum values for strict clients as breaking. Azure REST APIs typically use an `api-version` parameter and a review process for breaking changes; follow your org's equivalent.
- **Be liberal in what you accept, strict in what you emit:** tolerate unknown fields, never depend on undocumented behaviour (Hyrum's law: someone will depend on every observable behaviour, so document what is guaranteed).
- **Consumer-driven contract tests:** encode what *you* rely on as tests that run in the provider's pipeline (or yours against their preview environment), so a breaking change fails their build, not your production.
- **Decouple your timeline:** build against a mock/fake of the agreed contract, put the integration behind a feature flag, and agree a sandbox or preview endpoint date. Then their slip delays the flag flip, not your entire stream of work.
- **Design for their failure:** timeouts, retries, fallbacks and graceful degradation (see Performance & Reliability). Their outage should degrade your feature, not take down your component.

### Unblocking through partners
- **Map dependencies early.** For each: owner (team + named contact), what you need, by when, their commitment status (committed / best effort / not planned), and risk. Review it weekly; surface it in your team's planning (e.g. semester/quarterly planning) not in week 9.
- **Get an actual commitment.** "Sounds reasonable" in a chat is not a commitment. Ask for a work item in *their* backlog with a target sprint/iteration, and confirm it in writing.
- **Make it cheap for them to say yes.** Bring a crisp ask with the business reason, the smallest version that unblocks you, and offer help: write the design proposal, send the PR yourself (inner source), or write the tests. Many teams accept well-made PRs faster than feature requests.
- **Know their priorities.** Their manager is measured on their own goals; frame your ask in terms of shared org goals or customer impact, and accept "no" as data you plan around.
- **Escalate cleanly, not emotionally.** If a committed date slips and it threatens your milestone: first talk to the partner engineer, then jointly to both managers with options (descope, interim workaround, date move). An escalation is a request for a decision with clear options, not a complaint. Never surprise a partner by escalating over their head.
- **Close the loop:** thank partners publicly (and in their Connect-relevant channels), keep the dependency doc current, and record what you learned.

## Analogy
Cross-team dependencies are like a building project with subcontractors. The contract (blueprint and spec) says exactly what the electrician delivers where; you frame the walls with conduit in place (mocks and flags) rather than waiting for the electrician; and when they're delayed, you call them first, then the general contractor with options, not a shouting match.
**What it does not cover:** subcontractors are paid to serve you. Partner teams inside Microsoft usually are not; they have their own roadmap, so influence and shared goals matter more than contract enforcement.

## Worked Example
You own a document-sharing component and need a new `ListGrants` API from the identity-permissions team for a Q2 feature. A dependency entry and the ask you send:

```markdown
| Dependency | Owner | Need | Needed by | Status | Risk | Plan B |
|---|---|---|---|---|---|---|
| ListGrants API (paged, by resource) | Permissions team (eng contact + EM) | Preview endpoint + contract | Sprint 4 (preview), Sprint 7 (GA) | Committed: work item in their Sprint 4 backlog | Med: their team also on a security fix train | Fan-out over existing GetGrant with cache; 3x latency, OK for flagged ring 0/1 |

Message to the permissions engineer + EM:
"Hi — for the Q2 external-sharing feature (org OKR: reduce oversharing incidents)
we need a paged ListGrants(resourceId). I drafted a TypeSpec contract and a 1-page
design (link): additive, read-only, reuses your existing authZ. Smallest unblock:
preview endpoint in Sprint 4; we build against a mock until then behind a flag.
I'm happy to send the PR for the handler and contract tests if that's easier for
your team. Could we confirm in your Sprint 4 planning? If Sprint 4 can't work,
we'll ship ring 0/1 on a fan-out fallback and I'd want to align on a GA date."
```

In Sprint 5 the preview slips two weeks. You meet their engineer first, agree a revised date, then send both managers a three-line update with the options chosen (ring 0/1 on fallback; GA moves by one sprint). No surprise, no blame, and your Connect shows "delivered external-sharing to ring 1 on time despite upstream slip by building to contract with a fallback."

## Common Misconceptions
- "If it's in their backlog, it's committed." Ask for a target iteration and confirmation; many backlog items are never scheduled.
- "Escalating early is aggressive." Surfacing a risk early with options is responsible; surprising people late is what damages trust.
- "Adding an enum value is always non-breaking." It can break strict deserializers and exhaustive switches in consumers.
- "We'll integrate once their API is done." Without a mock and flag, their slip becomes your slip.
- "It's their bug, so it's their problem." Your customers see your component; owning it includes driving the fix through partners.

## Socratic Check
1. A partner says your feature request is "not planned this semester". Your milestone depends on it. What are your options?
<details><summary>Answer</summary>Treat the "no" as data. Options: offer to build it yourself as an inner-source PR under their review; find the smallest change they could accept; build a workaround on existing APIs; descope or reorder your milestone; or, if it is truly org-critical, take a joint escalation to both managers with the trade-offs clearly laid out for a prioritisation decision. Pick based on cost and risk, and communicate the plan.</details>

2. Why write consumer-driven contract tests instead of just reading the provider's API docs carefully?
<details><summary>Answer</summary>Docs describe intent; tests enforce the specific behaviour you depend on and run automatically in the provider's (or a shared) pipeline, so a breaking change fails a build before it reaches production. They also make Hyrum's-law dependencies explicit and visible to the provider.</details>

---

## Quick Summary
- Make the contract explicit (schema, errors, limits, SLO, owner) and evolve it additively with versioning.
- Decouple timelines with mocks, flags, preview endpoints and contract tests; design for the partner's failure.
- Track dependencies with owner, date, commitment status and Plan B; get real commitments in their backlog.
- Unblock by making yes cheap (smallest ask, offered PRs); escalate early, jointly, with options.

## Next Steps
- Practise: `/learn:practice Managing Cross-Team Dependencies`
- Quiz: `/learn:quiz Managing Cross-Team Dependencies`
