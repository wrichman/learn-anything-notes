# Writing Technical Proposals — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
A colleague asks you to review their draft RFC before it goes to five reviewers in three time zones. The draft, in summary:

> **Title:** Move product search to a new search service
> **Background (2 pages):** history of the search code since it was written, the libraries it uses, and the author's experience with a different search engine at a previous job.
> **Proposal:** build a new standalone search service with its own datastore; migrate all search traffic at once in a single release.
> **Alternatives:** "We could keep the current approach, but it is bad."
> **Reviewers:** "Anyone interested."
> **Timeline:** none stated.

Facts you know that are not in the draft: merchants with very large catalogues report admin product search taking several seconds; search queries contributed to database load during the last peak-season flash sales; the current search code lives in one component inside the Rails monolith and has two known slow query paths; another team is also unhappy with search and has been considering their own fix.

## Your task
- [ ] Rewrite the summary (3-5 sentences) so it stands alone: problem, proposal, decision needed, deadline.
- [ ] Draft a context section using the evidence above, plus measurable goals and two non-goals.
- [ ] Write an alternatives table with at least four options, including "do nothing" and "fix the two slow query paths in place", compared on the same criteria. Give a concrete reason for each rejection and a "what would change our mind" line.
- [ ] Replace the single-release migration with an incremental rollout and rollback plan.
- [ ] Design the async review: named roles (approvers, reviewers, informed), review window, how threads get resolved, and when a short call is justified.
- [ ] Write three review comments you would leave for the author, using kind and specific language.

## Hints
<details><summary>Hint 1</summary>The strongest competitor may be the cheapest one: fixing two known slow paths could deliver most of the merchant benefit. If the new service still wins, the RFC must say why.</details>
<details><summary>Hint 2</summary>The other team considering their own fix is a reason to make them a named reviewer or co-author, not to ship faster.</details>

## What good looks like
- Summary is readable on its own and names the decision and date.
- Problem is backed by merchant impact and peak-season evidence; background history is cut.
- Alternatives are steelmanned, include in-place fixes, and use shared criteria (merchant impact, peak reliability, effort, ops burden, reversibility).
- Rollout is behind a flag with percentage steps, a fallback and measurable go/no-go checks.
- Review process covers all time zones, has a decision date, and resolves every thread in writing.
- Feedback to the author critiques the document, not the person, and suggests specific changes.

## When you're done
Run `/learn:practice Writing Technical Proposals` in Claude Code and paste or point to your answer for feedback.
