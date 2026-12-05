# Working Backwards from the Customer — Practice

**Difficulty:** 🟢 Beginner · **Mode:** Scenario · **Time:** ~35 min

## Scenario
Your team owns the "package tracking" page. A product manager shares a first-draft PR/FAQ for a new feature, "Live Delivery Map", and asks you to add the engineering view before a review next week. The draft says:

> **Headline:** See exactly where your package is, live.
> **Summary:** Customers can watch their driver approach on a map in real time from the moment their package leaves the station, so they never miss a delivery.
> **Customer quote:** "I finally know when to be home."

Facts you know: driver devices report GPS location roughly every 30 seconds when they have signal; drivers make many stops; showing a driver's precise location long before arrival raises privacy and safety concerns; tracking page traffic is around 15,000 requests per second at peak.

## Your task
- [ ] Answer the five customer questions (who, problem, most important benefit, how we know, experience) and flag any the draft does not answer.
- [ ] Find every promise in the draft ("exactly", "live", "real time", "from the moment it leaves", "never miss") and turn each into a measurable requirement or propose a rewording.
- [ ] Write five internal FAQ entries covering the hardest technical, privacy and scaling questions, with your answer for each.
- [ ] Propose one input metric your team controls, the output metric it should move, and one guardrail metric, each defined precisely (numerator, denominator, window).
- [ ] Rewrite the headline and summary so they are honest about what you can deliver.

## Hints
<details><summary>Hint 1</summary>Does the customer actually need to see the driver from the station, or only in the last few stops? The narrower promise may be both more useful and safer.</details>
<details><summary>Hint 2</summary>30-second GPS updates and no signal in some areas mean "live" and "exactly" need definitions. What staleness would a customer accept?</details>

## What good looks like
- The customer problem (missing deliveries, waiting at home) is stated separately from the map solution.
- Each vague promise becomes a number or is softened, e.g. "location updated at least every 60 s once the driver is within 5 stops".
- FAQs cover privacy and driver safety, GPS gaps, fan-out load at 15k RPS, and what customers see when data is stale.
- Metrics are precise; the guardrail protects drivers or customers from a side effect (e.g. support contacts about inaccurate locations).
- The rewritten press release is plain, specific and promises only what the system can meet.

## When you're done
Run `/learn:practice Working Backwards from the Customer` in Claude Code and paste or point to your answer for feedback.
