# Operational Ownership & On-Call — Practice

**Difficulty:** 🟢 Beginner · **Mode:** Scenario · **Time:** ~30 min

## Scenario
You are an SDE on a team that owns a "saved addresses" service used by checkout. It runs in one AWS Region across three Availability Zones. You are primary on-call this week. At 18:40 (a busy evening period) these signals arrive within five minutes:

- Page: `PutAddress` 5xx rate 12% (alarm threshold 2% for 3 minutes).
- `GetAddresses` is healthy (0.05% errors, normal latency).
- Your team deployed a new address-validation library at 17:10; the deploy finished in all three AZs by 17:50.
- The downstream geocoding dependency (owned by another team) shows a latency spike on its public dashboard starting at 18:35.
- Hosts in one AZ show CPU at 85%; the other two at 40%.
- A customer-service teammate posts that some customers cannot save a new address during checkout.

## Your task
- [ ] Assign a severity using your own short scale (define it in one line per level) and justify it from customer impact.
- [ ] Write the first 30 minutes of your ticket log with timestamps: observations, hypotheses, decisions.
- [ ] Choose your first mitigation and explain why you chose it over the alternatives (rollback, shifting traffic away from the hot AZ, disabling geocoding via feature flag, scaling out).
- [ ] State when and whom you escalate to, and what you tell them in two sentences.
- [ ] After recovery, list three operability gaps this incident exposed and the change you would make for each (alarm, runbook, dashboard, kill switch or test).

## Hints
<details><summary>Hint 1</summary>Ask which signal correlates best with the start of impact. A deploy that finished 50 minutes before errors began is less suspicious than a dependency that spiked 5 minutes before.</details>
<details><summary>Hint 2</summary>Writes fail but reads are fine. What does `PutAddress` call that `GetAddresses` does not? Is there a way to degrade (save without geocoding, validate later) rather than fail?</details>

## What good looks like
- Severity is tied to customer impact (checkout partially blocked) and is set quickly, with a note on when you would raise it.
- The log separates facts from hypotheses and records each decision with a reason.
- Mitigation is reversible and fast; you do not start root-causing while customers are failing.
- Escalation to the dependency owner happens early with a clear, factual message.
- The AZ CPU signal is treated as a possible symptom (retries piling up) rather than assumed to be the cause.
- Follow-ups are specific and would make the next on-call faster: e.g. a dependency-latency alarm, a geocoding kill switch, a runbook section for "dependency degraded".

## When you're done
Run `/learn:practice Operational Ownership & On-Call` in Claude Code and paste or point to your answer for feedback.
