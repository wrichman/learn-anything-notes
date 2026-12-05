# Correction of Errors & Operational Reviews — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L5 → L6: SDE III, Senior Engineer → Correction of Errors & Operational Reviews
> **Level:** intermediate

---

## Positioning
At L5 you mitigate incidents, contribute to post-incident analysis and complete the action items assigned to you. At L6 you are expected to *author and drive* the Correction of Errors (COE) for significant events, push the analysis past the proximate trigger to the mechanism that allowed it, write action items that actually prevent recurrence, and use weekly operational reviews to spot trends before they become incidents. Amazon publicly describes the COE process (and AWS documents it in its Well-Architected guidance) as a blameless mechanism for learning from failures. The L6 shift is from "what broke" to "what in our system let it break, and how do we know it is fixed".

## Core Mechanism

### 1. COE structure and the five whys
- **A COE is a written document, not a meeting.** Typical sections, as publicly described: summary of the event; customer impact with numbers (who, how many, how long, what they experienced); timeline from trigger to detection, mitigation and recovery; metrics and graphs; the five whys analysis; what went well and what did not (including detection and response); lessons learned; action items with owners and dates.
- **Blameless means mechanism-focused.** "An engineer ran the wrong command" is never the root cause. Ask why the system allowed a single command to have that effect, why it was not caught, why the runbook suggested it. People acting reasonably with the information they had is the assumption.
- **Five whys is a tool for going deeper, not a rule of five.** Start from the customer impact and ask "why" repeatedly until you reach causes you can change. Branch when there are several contributing causes; incidents rarely have one root cause.
- **Analyse detection and response, not only the trigger.** Why did it take 25 minutes to detect? Why did mitigation take 40 more? Time-to-detect and time-to-mitigate often hold the most valuable action items.
- **Quantify impact precisely.** "Some customers saw errors" is not enough. "4.2% of PutItem requests in one Region failed with 5xx for 37 minutes, affecting about 18,000 customers" makes severity and priority clear.

### 2. Action items that stick
- **Prefer mechanisms over good intentions.** Amazon leaders often say "good intentions don't work, mechanisms do". "Engineers will be more careful" is not an action item. A deployment safety check, an automated guardrail, a test, an alarm or a changed default is.
- **Order of strength.** Eliminate the hazard (remove the dangerous option) > automate a guard (pipeline blocks the change, rate limit on the tool) > detect faster (alarm, canary) > document (runbook) > train. Use the strongest practical option.
- **Make them specific, owned and dated.** Each item has one owner, a due date and a clear definition of done. Track high-priority items to completion in weekly reviews; overdue COE actions are a signal leaders watch.
- **Generalise the fix.** Ask "where else could this happen?" If one service lacked a canary, check every service in the org. The best COEs prevent a class of incidents, not just the repeat.
- **Verify the fix works.** Re-run the failure scenario (game day, fault injection, test) to prove the action item would have prevented or shortened the event.

### 3. Weekly ops metrics and operational reviews
- **Weekly operational review meetings.** Amazon publicly describes teams and organisations reviewing operational dashboards every week: availability and latency against goals, high-severity tickets, pages per on-call, deployment health, and open COE action items. Reviews often pick a service's dashboard at random so every team keeps theirs meaningful.
- **Look at trends, not single points.** A slowly rising p99, a growing ticket queue or rising pages per week predicts the next incident.
- **Useful metrics.** Availability (good requests / total) per API; p99 and p99.9 latency vs target; number of high-severity incidents; time to detect and time to mitigate; pages per on-call week (and how many were actionable); repeat incidents (same cause class); overdue COE action items; change failure rate.
- **Discuss anomalies, not green numbers.** The review asks "what's behind this spike?" and expects the owner to know, or to come back with an answer. Saying "I'll find out" is fine; not knowing your own dashboard repeatedly is not.

## Analogy
A COE is like an aviation incident investigation. Investigators do not stop at "pilot error"; they ask why the cockpit design made the error likely, why the checklist did not catch it, and what change applies to every aircraft of that type. Weekly ops reviews are the maintenance logs: small trends in sensor readings are investigated before they become a failure in flight.

What it does NOT cover: aviation investigations can take months; a COE for a software service should be written within days while memories and logs are fresh, and its fixes can often ship within weeks.

## Worked Example
Event: a configuration change set a cache TTL to 0 in one Region; the database behind the cache was overwhelmed.

```text
Impact     22% of GetProduct requests failed (5xx) for 41 min in one Region; ~260k customer page views.
Timeline   10:02 config pushed to all hosts at once -> 10:03 DB CPU 100% -> 10:19 alarm (latency)
           -> 10:27 on-call engaged -> 10:38 config reverted -> 10:43 recovered.

Five whys
  Why did requests fail?           The database was overloaded by cache misses.
  Why were there cache misses?     TTL was set to 0 by a config change.
  Why was a 0 TTL accepted?        The config schema had no validation for TTL bounds.
  Why did it reach all hosts?      Config changes bypass the staged deployment used for code.
  Why did detection take 16 min?   No alarm on cache hit rate or DB CPU; only on p99 latency with 15-min window.

Action items (owner, due)
  A1 Validate TTL bounds in config schema; reject 0                          [eliminate]   owner-1, +2w
  A2 Deploy config through the same staged, one-AZ-first pipeline as code    [automate]    owner-2, +6w
  A3 Alarm on cache hit rate < 80% and DB CPU > 75% for 3 min                [detect]      owner-3, +1w
  A4 Audit org services for config paths that bypass staged deployment       [generalise]  owner-4, +4w
  Not an action item: "Be careful when editing config."
```

## Common Misconceptions
- "The root cause was human error." Human error is where the analysis starts; the mechanism that permitted it is the cause.
- "Five whys means exactly five." Stop when you reach causes you can change; branch for multiple contributing causes.
- "More action items means a better COE." A few strong mechanisms beat many weak promises.
- "COEs are punishment for the team that had the outage." They are a learning mechanism; blame makes people hide information.
- "Ops reviews are status reporting." They exist to find trends and anomalies before customers do.

## Socratic Check
1. A COE's action items are "add more code review on config changes" and "remind the team to double-check TTL values". Why are these weak, and what would be stronger?
<details><summary>Answer</summary>Both rely on human vigilance, which already failed once. Stronger: schema validation that rejects invalid TTLs (eliminates the hazard), config deployed through a staged pipeline with automatic rollback on alarms (automated guard), and alarms on cache hit rate (faster detection).</details>

2. In a weekly ops review, a service's p99 latency has risen 5% every week for six weeks but is still under target. What should happen?
<details><summary>Answer</summary>Treat the trend as an anomaly worth explaining even though the number is "green". The owner should identify the driver (data growth, a dependency, a code change, a hot key), project when it will breach the target, and either fix it or plan capacity. Waiting for the breach turns a cheap investigation into an incident.</details>

---

## Quick Summary
- A COE documents impact, timeline, five-whys analysis, detection and response, lessons and action items.
- Blameless: find the mechanism that allowed the error, not the person.
- Action items should be mechanisms: eliminate, automate, detect, then document; owned, dated, generalised and verified.
- Weekly ops reviews track availability, latency, incidents, pages, detection and mitigation times, and overdue actions.
- Investigate trends and anomalies, not just red numbers.

## Next Steps
- Practise: `/learn:practice Correction of Errors & Operational Reviews`
- Quiz: `/learn:quiz Correction of Errors & Operational Reviews`
