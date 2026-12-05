# Mechanisms Over Good Intentions — Learning Session

> **Date:** 2026-12-05
> **Topic:** Amazon Principal Engineer
> **Path:** L6 → L7: Principal SDE, Org-Wide Direction → Mechanisms Over Good Intentions
> **Level:** advanced

---

## Positioning
At L6 you fix problems by doing the work and asking your team to be more careful next time. At L7 that does not scale: you influence dozens of teams you do not manage, and "please remember to" fades in weeks. Amazon publicly describes the idea that good intentions don't work, mechanisms do: a mechanism is a complete process that produces the desired behavior repeatedly without depending on people remembering. The principal's leverage comes from designing mechanisms that change how a whole organization works, then checking that they actually do.

## Core Mechanism

### 1. Anatomy of a complete mechanism: tool, adoption, inspection
- **Tool.** The thing that converts input into the desired output: a linter, a deployment pipeline gate, a template, a dashboard, a checklist built into the workflow, an automated alarm. A good tool makes the right thing the easy thing.
- **Adoption.** How the tool gets used by the people who need it: defaults, onboarding, integration into existing workflows, training, and a clear owner. A tool nobody uses is not a mechanism.
- **Inspection.** How you know it is working and improve it: metrics on output, regular review (for example in a weekly operations meeting), audits, feedback from users. Inspection closes the loop and drives iteration of the tool.
- **The loop matters.** AWS public material describes mechanisms as a cycle: inputs, tool, outputs, with adoption and inspection feeding back into the tool. If any part is missing, the "mechanism" decays into a good intention with software attached.

### 2. Recognizing good intentions in disguise
- **"Everyone should..."** statements in postmortems and status emails are the classic smell: "Engineers should remember to add alarms", "Teams should review dependencies quarterly".
- **One-off pushes.** A big campaign to fix all missing alarms, with no gate preventing new ones, regresses within months.
- **Heroics.** If a process only works because one person checks it every Friday, it fails when they go on holiday.
- **Tools without inspection.** A dashboard nobody reviews is decoration.

### 3. Scaling practices across teams
- **Start with a real, measured problem.** "23% of Sev-2s in the last two quarters had no alarm firing before customers reported them" earns attention that "we need better alarms" does not.
- **Pilot with one or two willing teams.** Iterate the tool where you can watch it fail, then generalize.
- **Make it opt-out, not opt-in, where risk justifies it.** A pipeline template that includes default alarms and a gate gets far more adoption than a wiki page. Reserve hard blocking gates for high-risk properties and give an exception path with an owner and expiry.
- **Find the existing forum for inspection.** Attach the metric to a review that already happens (a weekly operational review, a launch readiness review) rather than inventing a new meeting.
- **Measure the outcome, not activity.** "Percentage of services with alarms" is an input metric; "percentage of Sev-2s detected by alarm before customer report" is the output you care about. Track both.
- **Hand off ownership.** A mechanism owned by one principal dies when they move on. Name a team owner and budget for maintenance.
- **Mind the cost to teams.** Every mechanism taxes engineers' time. Remove or simplify mechanisms that no longer pay their way.

### Mechanism design checklist
Problem with data; desired output; tool (makes right thing easy); adoption path (defaults, integration, owner); inspection (metric, forum, cadence); exception path; cost to teams; owner after hand-off; review date to retire or improve.

## Analogy
Asking people to remember to wash their hands is a good intention. A mechanism is a sink by the door, soap that dispenses automatically (tool), a rule that you cannot enter the kitchen without passing it (adoption), and a periodic inspection with results posted (inspection).

What it does NOT cover: kitchens have one obvious hazard; software organizations have many competing risks, so mechanisms must be prioritized by cost and benefit rather than added for every lesson learned.

## Worked Example
Several COEs across an organization end with "teams should test rollback before deploying". A principal turns it into a mechanism:

```text
Problem (data): 7 of 31 Sev-2s in 2 quarters involved a failed rollback;
  median extra customer impact 42 minutes.
Desired output: every production deployment has a rollback path proven
  in pre-prod within the last 30 days.

Tool:     pipeline stage "rollback-verify": deploys N, rolls back to N-1,
          runs smoke tests in pre-prod; records result + timestamp.
Adoption: added to the shared pipeline template (default on);
          pilot with 2 teams for 6 weeks; then enabled for all;
          exception requires owner + expiry date in config.
Inspection: weekly ops review shows % of deploys with verified rollback
          (input) and failed-rollback incidents per quarter (output);
          exceptions older than 60 days listed by team.
Owner: deployment-tools team; principal reviews quarterly for 2 quarters.
Cost: adds ~6 min to pre-prod stage; accepted given incident data.
Result after 2 quarters (target): failed-rollback incidents 7 -> <=1.
```

## Common Misconceptions
- "A mechanism is a tool." A tool without adoption and inspection is an unused tool.
- "More mechanisms means more rigor." Each one costs time; unused or obsolete mechanisms should be retired.
- "A big cleanup campaign fixes the problem." Without a gate or default, the problem returns.
- "Blocking gates are always best." Hard gates fit high-risk properties; elsewhere, defaults, visibility and inspection get adoption with less friction.
- "Once launched, the mechanism is done." Inspection should keep changing the tool, and ownership must outlive the person who built it.

## Socratic Check
1. A COE action item reads: "Remind all engineers to update the runbook when changing alarms." Why is this weak, and what would a mechanism look like?
<details><summary>Answer</summary>It relies on memory and will decay. A mechanism might link alarm definitions to runbook sections in code, with a CI check that fails when an alarm is added or changed without a corresponding runbook entry (tool), enabled by default in the shared repository template (adoption), plus a weekly report of alarms with stale or missing runbooks reviewed in the ops meeting (inspection).</details>

2. You launched a dependency-review dashboard six months ago. Usage is near zero. Which part of the mechanism failed, and what do you do?
<details><summary>Answer</summary>Adoption and inspection: the tool exists, but nothing puts it in people's workflow and no forum reviews it. Fix by integrating the output where people already look (pipeline warnings, launch readiness, weekly ops review), giving it an owner, and measuring an outcome. If after that it still does not change behavior, retire it.</details>

---

## Quick Summary
- Good intentions decay; mechanisms produce behavior repeatedly without relying on memory.
- A complete mechanism has a tool, adoption and inspection, in a loop that improves the tool.
- Smells: "everyone should", one-off campaigns, heroics, dashboards nobody reviews.
- Scale by starting from data, piloting, making defaults opt-out, attaching inspection to existing forums, and handing off ownership.
- Measure outcomes, mind the cost to teams, and retire mechanisms that stop paying their way.

## Next Steps
- Practise: `/learn:practice Mechanisms Over Good Intentions`
- Quiz: `/learn:quiz Mechanisms Over Good Intentions`
