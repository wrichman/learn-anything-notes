# Code Review & Mentoring Juniors — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~35 min

## Scenario
A new-grad SDE (level 59, four months on the team) opens a PR against the component you own: a background worker that deletes expired user sessions from a shared Cosmos DB container. The diff, in summary:

```csharp
public async Task CleanupAsync()
{
    var expired = await _container.GetItemLinqQueryable<Session>(true)
        .Where(s => s.ExpiresAt < DateTime.Now).ToListAsync();   // loads all into memory
    foreach (var s in expired)
    {
        try { await _container.DeleteItemAsync<Session>(s.id, new PartitionKey(s.userId)); }
        catch (Exception) { }                                    // swallow everything
    }
    Console.WriteLine("cleanup done");
}
```

Plus: the cleanup runs every minute on every instance (12 instances), there are no tests, variable names use mixed casing, and the PR description is "session cleanup". Another senior on the team has already left 14 comments, all about naming and formatting, and the junior has messaged you privately asking whether they are "bad at this".

## Your task
- [ ] Write your review as you would post it: a summary comment plus labelled comments (`blocking:`, `suggestion:`, `question:`, `nit:`, `praise:`), ordered by importance.
- [ ] Identify at least four design/correctness/operability issues in the snippet and setup (not style).
- [ ] Write a short (3-5 sentence) private reply to the junior.
- [ ] Plan a 60-minute pairing session: goal, who drives, two questions you will ask, and the follow-up you will leave them with.
- [ ] Propose one team-level change so the style comments stop needing a human, and how you would raise it with the other senior.

## Hints
<details><summary>Hint 1</summary>Think about scale (all expired items in memory, cross-partition queries, RU cost), concurrency (12 instances deleting the same items), time (`DateTime.Now` vs UTC), error handling (swallowed exceptions, 429 throttling) and observability (`Console.WriteLine` on a service).</details>
<details><summary>Hint 2</summary>Cosmos DB has a built-in per-item TTL feature. Sometimes the best review comment is "do we need this code at all?"</details>

## What good looks like
- Leads with the problem/approach (e.g. container TTL could replace the worker) before line-level issues.
- Blocking comments are reserved for real risk: unbounded memory, duplicate work across instances, swallowed errors, UTC bugs, RU/throttling, no telemetry or tests.
- Comments explain *why* and ask questions; tone reviews the code, not the person; includes genuine praise.
- Reply to the junior is reassuring, specific, and offers time.
- Pairing plan has the junior driving, think-aloud prompts and a written follow-up.
- Style issues are routed to analyzers/`.editorconfig`, raised with the peer privately and constructively.

## When you're done
Run `/learn:practice Code Review & Mentoring Juniors` in Claude Code and paste or point to your answer for feedback.
