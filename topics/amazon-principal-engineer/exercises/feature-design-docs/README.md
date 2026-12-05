# Feature Design Docs — Practice

**Difficulty:** 🟢 Beginner · **Mode:** Scenario · **Time:** ~40 min

## Scenario
Your team owns the "order notifications" service that sends emails and mobile push messages when an order ships. Product wants a new feature: customers can choose "quiet hours" (for example 22:00-07:00 in their time zone) during which push notifications are held and delivered when quiet hours end. Emails are unaffected. Facts:

- About 40 million notifications per day, peaking near 2,500 per second.
- Customer preferences live in a preferences service owned by another team (p99 read latency 30 ms, 99.9% availability).
- Notifications are currently sent within seconds of the shipping event via a queue and a fleet of workers.
- Some notifications are time-sensitive (for example "your driver is 5 minutes away").
- Your manager wants a design review in one week.

## Your task
- [ ] Write a one-paragraph problem statement focused on the customer.
- [ ] Write two or three tenets specific enough to decide a tradeoff (one should address time-sensitive notifications).
- [ ] List functional requirements, non-functional requirements with numbers, and at least two non-goals.
- [ ] Describe two real options (for example: check preferences at send time and delay via a scheduled queue, versus store held notifications in a table and sweep when quiet hours end) and compare them in a table.
- [ ] Recommend one, mark which decisions are one-way vs two-way doors, and list failure modes (preferences service down, time-zone changes, a backlog of held notifications at 07:00).
- [ ] Name your reviewers and the specific question you want each to answer.

## Hints
<details><summary>Hint 1</summary>Think about what happens at 07:00 local time in a large time zone: every held notification wants to go at once. How do you avoid a self-inflicted traffic spike?</details>
<details><summary>Hint 2</summary>If the preferences service is unavailable, do you send (and possibly wake someone) or hold (and possibly delay a time-sensitive message)? Your tenets should answer this.</details>

## What good looks like
- Problem statement names the customer and the pain, not the solution.
- Tenets break real ties (e.g. "time-sensitive notifications ignore quiet hours", "when unsure, hold rather than wake").
- Non-functional requirements include latency or delay bounds, throughput at peak and the 07:00 release rate.
- Options are genuinely different and compared on the same criteria.
- One-way doors (stored data format, preference semantics) are identified separately from tunable choices.
- Failure modes include dependency outage, backlog release, and time-zone or daylight-saving edge cases.
- Reviewers include the preferences-service owners.

## When you're done
Run `/learn:practice Feature Design Docs` in Claude Code and paste or point to your answer for feedback.
