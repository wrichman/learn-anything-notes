# Code Review & Pairing — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Scenario · **Time:** ~40 min

## Scenario
A developer who joined the team three months ago opens a PR titled "Add discount usage counter". Merchants want to see how many times each discount code has been used. The PR description is one line. In summary, the diff:

```ruby
# components/checkout/app/services/complete_checkout.rb
def call
  order = create_order!
  order.discount_codes.each do |code|
    code.usage_count = code.usage_count + 1       # read-then-write
    code.save!
    HTTP.post(code.shop.analytics_webhook_url, json: { code: code.code })   # inline webhook
  end
  order
end

# db/migrate/20261201_add_usage_count.rb
add_column :discount_codes, :usage_count, :integer, null: false   # large table, no default
```

There is one test that checks the counter goes from 0 to 1 for a single order. The developer mentions in the team channel that they have been going back and forth on this for two days and are not sure about the approach. A big sale period starts in three weeks, during which popular discount codes are used thousands of times per minute.

## Your task
- [ ] Write the review as you would post it: a summary comment first, then labelled comments (`blocking:`, `suggestion:`, `question:`, `nit:`, `praise:`), ordered by importance.
- [ ] Identify at least five design, correctness or operability issues (not style), including at least one about deployability and one about peak-traffic behaviour.
- [ ] Propose a better design in a few sentences (where the counting happens, how it stays correct under concurrency, what moves out of checkout).
- [ ] Plan a 60-minute remote pairing session: goal, who drives, three questions you will ask, and the written follow-up.
- [ ] Rewrite the PR description template you would suggest the team adopt, in six lines or fewer.

## Hints
<details><summary>Hint 1</summary>Consider: a migration that adds a NOT NULL column with no default on a large table, mixed with behaviour; a lost-update race on the counter; one hot row per popular code during a sale; an external HTTP call inside checkout; a component boundary crossing from checkout into discount internals.</details>
<details><summary>Hint 2</summary>Does the count need to be exact and real-time on the checkout path? Counting asynchronously from order events, or with an atomic increment in a job, may be enough. Ask the merchant-facing question before the technical one.</details>

## What good looks like
- Summary leads with the approach (move counting and the webhook out of the checkout request) and offers to pair.
- Blocking comments are reserved for real risk: unsafe migration, lost updates, hot-row contention at peak, synchronous webhook, missing idempotency, boundary violation, thin tests.
- Comments explain why and propose what; tone is about the code, includes specific praise, and uses labels consistently.
- Pairing plan has the author driving, genuine questions, a time box and a written summary.
- The description template covers what, why, how tested, rollout and rollback.

## When you're done
Run `/learn:practice Code Review & Pairing` in Claude Code and paste or point to your answer for feedback.
