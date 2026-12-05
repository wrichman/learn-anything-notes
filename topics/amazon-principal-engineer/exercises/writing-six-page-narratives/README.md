# Writing Six-Page Narratives — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~45 min

## Scenario
You are a senior engineer on a team that owns a "seller notifications" service. You want your director to fund a two-quarter project to replace a homegrown message queue with a managed queue service. A teammate has drafted the opening of the narrative and asked you to fix it before the reading-room review in two weeks:

> Our queue is old and has caused lots of problems over the years. It is very hard to operate and on-call hates it. Moving to a managed service would be much better and significantly cheaper. We think this is a great opportunity. Key benefits:
> - Better reliability
> - Lower cost
> - Happier engineers
> - Modern technology
>
> We will need some engineers for a while. Most stakeholders agree.

Facts you have: 11 high-severity incidents in 12 months were caused by the queue (out of 19 total for the team); on-call spends about 6 hours per week on queue maintenance; current queue infrastructure costs a known amount per month, and your estimate shows the managed option at roughly 30% less at current volume but 10% more if volume triples; migration needs about 3 engineers for 2 quarters; two consuming teams depend on a message-ordering guarantee the managed service only provides with a lower throughput limit.

## Your task
- [ ] Rewrite the opening as an introduction that states the purpose and the ask in the first two sentences.
- [ ] Mark every weasel word or adjective in the draft and replace each with a number with context, or delete it.
- [ ] Write the "options considered" section in prose with at least three options (including "keep and harden the current queue"), and a small comparison table.
- [ ] Write one paragraph that presents the strongest argument against your recommendation (cost at 3x volume, ordering) and how you address it.
- [ ] List five questions you expect in the reading room and your one-sentence answers.
- [ ] Outline the remaining sections of the memo and what goes in the appendix.

## Hints
<details><summary>Hint 1</summary>"Happier engineers" is an adjective; "6 on-call hours per week returned to feature work" is data. What decision does each data point support?</details>
<details><summary>Hint 2</summary>The cost crossover at higher volume is the strongest objection. Don't hide it; state the volume at which the managed option becomes more expensive and why you still recommend it (or a mitigation).</details>

## What good looks like
- The first paragraph states the decision requested, the cost and the time frame.
- No unquantified adjectives remain; every number has a comparison or baseline.
- Options are real, including improving the status quo, and the table and prose agree.
- Counter-arguments are stated fairly with data and a response.
- Anticipated questions cover cost assumptions, ordering, migration risk and what will not get built.
- The structure fits within six pages with supporting data moved to an appendix.

## When you're done
Run `/learn:practice Writing Six-Page Narratives` in Claude Code and paste or point to your answer for feedback.
