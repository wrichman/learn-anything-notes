# Working in a Modular Rails Monolith — Practice

**Difficulty:** 🟢 Beginner · **Mode:** Hands-on code · **Time:** ~40 min

## Scenario
You have joined a team that owns the `orders` component of a large Rails modular monolith. Components are packages with a `package.yml` listing allowed dependencies, and CI runs a packwerk-style check. Your first ticket: "Show the customer's loyalty tier on the order page." Loyalty data lives in the `loyalty` component, which you have never opened. The current dependency declarations are:

```text
orders     -> [inventory, billing]
inventory  -> []
billing    -> [orders]        # recorded in billing's todo file as known debt
loyalty    -> [customers]
customers  -> []
```

To practise, you will build a tiny version of the dependency checker so you understand exactly what it reports.

## Your task
- [ ] Open `starter.py` and implement `find_violations`, `new_violations` and `find_cycle` so the self-checks pass (`python3 starter.py`).
- [ ] Write the steps you would take to find where loyalty tier is computed, starting from the order page route. Name the commands you would run.
- [ ] Decide how `orders` should get the loyalty tier: which public entry point you would look for, what you would change in `package.yml`, and who you would ask before merging.
- [ ] The `billing -> orders` edge creates a cycle with `orders -> billing`. Propose one way to remove it and explain the tradeoff.
- [ ] Write a three-line PR description section titled "Boundaries" for your change.

## Hints
<details><summary>Hint 1</summary>A reference is a violation when the referencing package is different from the defining package and the defining package is not in the referencing package's declared dependencies. A violation is "new" if it is not already in the todo list.</details>
<details><summary>Hint 2</summary>Cycle detection is a depth-first search that tracks nodes on the current path. When you reach a node already on the path, the slice of the path from that node onward is the cycle.</details>

## What good looks like
- Checker code is short, readable and passes all self-checks.
- Navigation steps go from route to controller to presenter/service to the owning component, and include reading that component's tests and public folder.
- The change calls a public loyalty entry point rather than a private model, declares the dependency, and names the owning team as the people to agree it with.
- The cycle fix inverts the dependency (event or callback) or moves code to the data owner, with the cost stated.
- The PR "Boundaries" section is specific: dependency added, why, and no new todo entries.

## When you're done
Run `/learn:practice Working in a Modular Rails Monolith` in Claude Code and paste or point to your answer for feedback.
