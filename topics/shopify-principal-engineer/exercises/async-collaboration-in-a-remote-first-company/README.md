# Async Collaboration in a Remote-First Company — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~35 min

## Scenario
You are the staff developer on a project to replace how shipping rates are cached. The work touches three teams:

- **Your team** (shipping rates): 5 developers in UTC-5 and UTC-8.
- **Checkout**: owners of the code that calls your rates; based mostly in UTC+1.
- **Platform caching**: owners of the shared cache infrastructure; based mostly in UTC+8.

Current state of collaboration:
- A weekly 60-minute "sync" at 16:00 UTC-5 (late night in UTC+8; the caching team stopped attending).
- Key decisions (cache key format, TTL, invalidation on rate changes) were made in a chat thread with 140 messages; nobody can find the final answer.
- A Checkout developer asked a question two days ago, "Is the old cache endpoint going away?", and got no reply.
- Your manager wants a status update but there is no written one; they keep asking in direct messages.

## Your task
- [ ] Write the reply to the Checkout developer's unanswered question, including what you will do so this does not recur.
- [ ] Reconstruct a decision log with at least three entries (cache key format, TTL, invalidation) using a consistent template: date, decision, options considered, rationale, decided by, consulted, revisit if.
- [ ] Redesign the weekly sync: what moves to writing, whether a meeting remains, when it is held, and how outcomes are shared.
- [ ] Write the first weekly project update (status, what changed, risks, asks) in under 200 words.
- [ ] Write a short team agreement on channels and response times (chat, documents, review requests, pages).

## Hints
<details><summary>Hint 1</summary>Put the ask and the deadline (with time zone) in the first lines. A cold reader from the caching team should understand the update without the chat history.</details>
<details><summary>Hint 2</summary>For the reconstructed decisions, it is fine to mark one as "proposed, needs confirmation from Platform caching by date X" rather than pretend it was settled.</details>

## What good looks like
- The reply answers directly, gives a date, and links to where the answer will live.
- Decision-log entries are consistent, include rejected options and revisit conditions, and flag anything still unconfirmed.
- The sync is mostly replaced by writing; any remaining meeting rotates times or has a pre-read and written outcomes.
- The update is short, quantified where possible, and has explicit asks with owners and UTC deadlines.
- The channel agreement distinguishes urgent from non-urgent and sets realistic response times.

## When you're done
Run `/learn:practice Async Collaboration in a Remote-First Company` in Claude Code and paste or point to your answer for feedback.
