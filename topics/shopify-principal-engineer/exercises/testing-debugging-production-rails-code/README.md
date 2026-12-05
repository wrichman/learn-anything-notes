# Testing & Debugging Production Rails Code — Practice

**Difficulty:** 🟢 Beginner · **Mode:** Hands-on code · **Time:** ~45 min

## Scenario
Two problems land on your team in the same week. First, `RefundServiceTest#test_partial_refund_updates_balance` has failed 6 times in the last 80 CI runs, on commits that did not touch refunds; people have started clicking "retry". Second, a merchant reports that the "Export orders" page is very slow since Tuesday. You have a sample of CI run history, a few structured log lines and a trace for one slow export request (all in `starter.py`). There is no Ruby in this exercise: you will write small Python tools that mirror what you would do with real CI and observability data.

## Your task
- [ ] Open `starter.py` and implement `classify_tests`, `parse_log_line` and `find_repeated_queries` so the self-checks pass (`python3 starter.py`).
- [ ] For the flaky refund test, list three likely causes given that it touches money amounts, timestamps and an after-commit job, and describe how you would confirm each.
- [ ] Write your team's flaky-test policy in five bullet points (quarantine, owner, deadline, what "fixed" means, what retries are allowed).
- [ ] Using the log and trace output from your tools, write a short debugging note for the slow export: scope, example request id, hypothesis, the test you would add, and the fix.

## Hints
<details><summary>Hint 1</summary>A test is flaky if the same commit has at least one pass and at least one fail. That rule needs no guesswork about the code.</details>
<details><summary>Hint 2</summary>To group "the same query with different ids", normalise SQL: replace quoted strings and numbers with `?` and collapse whitespace. Then count.</details>

## What good looks like
- Tools are small, correct and pass all self-checks.
- Flaky-test causes are specific (frozen vs real time, unordered query results, async job timing, leaked state) with a concrete way to confirm each (fixed seed, loop runs, isolation).
- Policy keeps CI trustworthy: fast quarantine, named owner, a deadline, and no silent automatic retries.
- Debugging note moves from scope to one request id to the trace evidence, names the N+1 and proposes a query-count test plus preload/batching fix.

## When you're done
Run `/learn:practice Testing & Debugging Production Rails Code` in Claude Code and paste or point to your answer for feedback.
