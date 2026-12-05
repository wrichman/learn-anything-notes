# Async Collaboration in a Remote-First Company — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L6 → L7: Staff Developer, Technical Leadership → Async Collaboration in a Remote-First Company
> **Level:** intermediate

---

## Positioning
Shopify publicly describes itself as "digital by design": remote-first, with teams spread across many time zones. At L6 you can get by collaborating mostly inside your own team's overlap hours. At L7 your work spans several teams and time zones, so your leverage depends on how well you move decisions forward in writing: people who never share a meeting with you must be able to understand context, give input, and see what was decided. The bar shifts from "I communicate clearly in meetings" to "work progresses while I am asleep."

## Core Mechanism

### 1. Writing over meetings
- **Default to a written artifact.** Proposals, project updates, incident summaries and decisions start as documents or structured posts, not calls. Writing scales to any number of readers and time zones and leaves a record.
- **Write for the cold reader.** Assume the reader has none of your context: link the previous decision, define acronyms, state the ask in the first lines. "Context → ask → deadline → details" is a reliable order.
- **Make asks explicit and addressable.** "@Cart owners: please approve or object to option B by Wednesday 17:00 UTC" gets a response; "thoughts?" usually does not.
- **Use meetings for what writing does badly.** Building relationships, resolving a stuck disagreement, sensitive feedback, brainstorming with high ambiguity. Even then, share a pre-read and write the outcome down afterwards.
- **Regular written updates.** A short weekly project update (status, what changed, risks, asks) replaces several status meetings and lets leaders and adjacent teams self-serve.

### 2. Working across time zones
- **Design for handoffs, not overlap.** Leave a note at the end of your day: what you did, where you are blocked, what the next person can pick up. This turns time-zone spread into a relay rather than a delay.
- **Protect the few overlap hours.** Reserve them for things that genuinely need real-time interaction; do not fill them with status updates.
- **Rotate meeting times** when a recurring meeting is unavoidable, so the same people do not always take the late-night or early-morning slot.
- **State times in UTC (or with the time zone) and include deadlines that account for the furthest time zone.** "End of Thursday" is ambiguous across fourteen hours.
- **Set response-time expectations.** For example: chat within a working day, review requests within two working days, pages immediately. Then people stop treating every message as urgent.
- **Choose the right channel.** Chat for quick, ephemeral coordination; documents or issues for anything that needs to be found later; pages only for real incidents.

### 3. Decision logs
- **Record decisions where work happens.** A decision log in the project doc, an architecture decision record (ADR) next to the code, or a pinned decisions section in the team's project page.
- **Capture the essentials:** date, decision, options considered, rationale, who decided, who was consulted, and what would cause a revisit.
- **Close the loop.** When a decision comes out of a chat thread or a call, someone writes it into the log and links it back from the thread. Decisions that exist only in someone's memory get re-litigated.
- **Make status explicit:** proposed, accepted, superseded (with a link to the replacement). New joiners can then reconstruct why the system looks the way it does.

### Async habits checklist
Ask in the first lines; deadline with time zone; named responders; links to prior context; end-of-day handoff notes; weekly written update; decision logged and linked; meeting outcomes written down.

## Analogy
Good async collaboration is like a relay race across time zones: each runner hands the baton (a clear note) to the next, so the race continues around the clock. Meetings are like stopping the race so every runner can stand in one place: sometimes necessary, always expensive.

What it does NOT cover: relay runners do not need to trust or know each other. Remote collaboration still needs relationships, which is why occasional synchronous time and in-person gatherings remain valuable.

## Worked Example
A staff developer coordinates a change across teams in Ottawa, Berlin and Singapore. Instead of booking a call that would be late at night for someone, they post:

```text
[Decision needed] Order-export API: paginate by cursor instead of page number
Ask: Reporting and Data Export owners, approve option B or object
Deadline: Wednesday 15:00 UTC (covers Singapore end-of-day Wednesday)

Context: export timeouts for large shops (link to incident summary);
         previous discussion (link) agreed timeouts must be fixed before peak.
Options:  A keep page numbers + longer timeout | B cursor pagination | C async export file
Recommendation: B now, C later if exports > 1M rows become common.
Impact on you: Reporting must change its client (est. 2 days); we will pair if useful.

If no objection from an owner by the deadline, I will follow up with them
directly before treating it as approved.
```

Later, in the project's decision log:

```text
2026-11-12  Cursor pagination for order export (B)        Status: accepted
  Decided by: Order Platform staff dev; approved by Reporting, Data Export owners
  Rejected: A (timeouts recur at peak), C (larger change; revisit at 1M+ rows)
  Revisit if: export sizes routinely exceed 1M rows
  Thread: <link>   RFC: <link>
```

## Common Misconceptions
- "Async means slow." With clear asks, deadlines and handoffs, work progresses around the clock; meetings that wait for a shared slot are often slower.
- "Writing everything down is bureaucracy." Short, structured writing replaces meetings and repeated explanations; aim for the minimum that a cold reader needs.
- "No reply means agreement." Follow up directly with named owners; silence is ambiguous.
- "Remote-first means no meetings." It means meetings are deliberate, documented, and reserved for what writing cannot do well.
- "The decision is in the chat thread, so it is recorded." Chat scrolls away; put decisions in a log that people will find later.

## Socratic Check
1. A decision about a shared database migration was made in a call with four people. Two affected teams were not present. What should happen next?
<details><summary>Answer</summary>Write the decision into the decision log and the project doc with rationale, options and revisit conditions, then post a short summary to the affected teams with an explicit invitation to raise concerns by a deadline. The call made a proposal; the written record and the chance for absent owners to respond make it a decision they can trust.</details>

2. Your team spans 11 hours of time difference and has one recurring weekly sync at a time that is late evening for two people. What would you change?
<details><summary>Answer</summary>First ask whether the meeting is needed: move status content into a written weekly update. If real-time discussion is still valuable, shorten it, rotate the time so the inconvenience is shared, share a pre-read, and write up outcomes for those who cannot attend.</details>

---

## Quick Summary
- Default to writing; write for the cold reader with the ask, deadline and owners up front.
- Use meetings deliberately for relationships, deadlocks and sensitive topics, and document their outcomes.
- Treat time zones as a relay: end-of-day handoffs, UTC deadlines, rotated meeting times, clear response expectations.
- Keep decision logs with rationale, owners and revisit conditions, linked from where the work happens.
- Never treat silence as approval; follow up with named owners.

## Next Steps
- Practise: `/learn:practice Async Collaboration in a Remote-First Company`
- Quiz: `/learn:quiz Async Collaboration in a Remote-First Company`
