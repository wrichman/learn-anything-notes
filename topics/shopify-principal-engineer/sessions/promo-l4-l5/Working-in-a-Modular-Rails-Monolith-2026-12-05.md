# Working in a Modular Rails Monolith — Learning Session

> **Date:** 2026-12-05
> **Topic:** Shopify Principal Engineer
> **Path:** L4 → L5: Software Developer, Shipping Independently → Working in a Modular Rails Monolith
> **Level:** beginner

---

## Positioning
At L4 you change code inside one area with guidance on where things live. At L5 you are expected to find your own way through a very large Ruby on Rails codebase, put new code in the right component, and respect the boundaries between components without someone pointing them out in review. Shopify has publicly described its core commerce application as a *modular monolith*: one deployable Rails app, split internally into components with declared dependencies, checked by its open-source tool packwerk. Shipping independently there means your changes make the boundaries clearer, not blurrier.

## Core Mechanism

### 1. Components and boundaries
- **One app, many components.** A modular monolith keeps a single repository, test suite and deploy, but organises code into components (for example "checkout", "orders", "inventory", "billing"). Each has its own directory with models, services, jobs and tests, and an owning team.
- **Public API vs private internals.** Each component exposes a small set of entry points (service objects, query objects, events) that other components may call. Everything else, including most ActiveRecord models, is treated as private. Reaching into another component's model and calling `.where` on it is the typical boundary violation.
- **Dependencies point one way.** Components declare which others they depend on. The dependency graph should be acyclic: if `orders` depends on `inventory`, then `inventory` should not call back into `orders`; it should publish an event or accept a callback instead.
- **Why bother, if it all deploys together?** Boundaries let teams change internals without breaking strangers, make ownership obvious, keep test runs and code loading focused, and leave the option to extract a service later. Without them, a large monolith tends to become a "big ball of mud" where any change can break anything.

### 2. Packwerk-style dependency checks
- **Packages.** In packwerk, a package is a directory with a `package.yml`. It can declare `enforce_dependencies: true` and a list of `dependencies:` it is allowed to reference.
- **Static analysis of constant references.** Packwerk parses Ruby files, resolves constant references (such as `Inventory::StockLevel`) to the package that defines them, and reports a *dependency violation* when a package references a constant from a package it has not declared. Privacy checks (only referencing a package's public folder) exist as an extension in more recent versions.
- **Todo files record existing debt.** Existing violations are recorded in a per-package todo file (`package_todo.yml` in recent versions) so the check can run in CI from day one. New violations fail the check; the todo list should only shrink.
- **What to do when the check fails.** Options, in rough order of preference: call the other component's public API instead; move the code to the component that owns the data; invert the dependency with an event or interface; or, if the dependency is genuinely correct, declare it in `package.yml` and get the owning team's agreement. Adding to the todo file to make CI green is the last resort and should be called out in the PR.
- **It is static, not magic.** Dynamic constant lookup (`const_get`, string-built class names) and metaprogramming can hide references from the checker. A clean check is evidence, not proof.

### 3. Finding your way around
- **Start from the request or job.** For an HTTP feature, find the route (`bin/rails routes | grep ...`), then the controller action, then the service or model it calls. For background work, start from the job class and its `perform`.
- **Use ownership metadata.** Component directories, `package.yml` metadata and a CODEOWNERS-style file tell you which team owns code and who to ask. Ask early in the owning team's channel rather than guessing.
- **Search well.** `git grep` or ripgrep for the constant, the database column, the GraphQL field name or the log message you saw. `git log -p --follow` and blame on a file show why it changed and which PR introduced it.
- **Read the tests first.** A component's tests are the most honest documentation of its public behaviour and its edge cases.
- **Use the console carefully.** `bin/rails console` against a development database is great for exploring associations and queries; never experiment against production data.

### Boundary checklist for a PR
New code lives in the component that owns the data; cross-component calls use public entry points; no new packwerk violations (or a stated reason and owner agreement); dependency graph still acyclic; tests live beside the code they cover.

## Analogy
A modular monolith is an apartment building. Everyone shares one foundation, plumbing and street address (one deploy), but each apartment has a front door (public API) and you knock rather than walk through a neighbour's kitchen. Packwerk is the building inspector checking that nobody has knocked a hole in a shared wall.

What it does NOT cover: in a real building, walls are physical. In code, a boundary only exists because tooling and reviewers enforce it, and runtime tricks can bypass the inspector.

## Worked Example
You are asked to show "low stock" warnings on the order detail page. Your first draft, inside the `orders` component:

```ruby
# components/orders/app/presenters/order_presenter.rb
def low_stock_items
  line_items.select do |li|
    Inventory::StockLevel.where(variant_id: li.variant_id).sum(:available) < 5   # private model of another component
  end
end
```

CI fails:

```text
components/orders/app/presenters/order_presenter.rb:4
Dependency violation: ::Inventory::StockLevel belongs to 'components/inventory',
but 'components/orders' does not specify a dependency on 'components/inventory'.
```

Better version, after reading `components/inventory`'s public folder and its tests:

```ruby
# components/orders/package.yml  ->  dependencies: [components/inventory]   (agreed with the inventory team)
def low_stock_items
  levels = Inventory.available_quantities(variant_ids: line_items.map(&:variant_id))  # public API, one batched query
  line_items.select { |li| levels.fetch(li.variant_id, 0) < LOW_STOCK_THRESHOLD }
end
```

The second version uses a public entry point, fixes an N+1 query as a side effect, declares the dependency explicitly, and leaves inventory free to change how `StockLevel` is stored.

## Common Misconceptions
- "A monolith has no architecture." A modular monolith has explicit components and enforced dependencies; it just shares a deploy.
- "Microservices are the only way to get boundaries." Boundaries are a code-organisation property; network calls add latency and failure modes without guaranteeing good design.
- "If packwerk passes, the design is fine." It catches static constant references only; it cannot judge whether the code belongs in that component.
- "Adding to the todo file is how you fix a violation." It defers the problem and grows debt; treat it as an exception that needs a reason.
- "I should understand the whole codebase before changing it." Nobody does. Learn the path from your entry point to the data, and the boundaries you cross.

## Socratic Check
1. Component `billing` needs to know when an order is refunded. `orders` already depends on `billing`. Why is "just call `Billing` from `orders`" fine but "call `Orders::Refund` from `billing`" a problem, and what would you do instead?
<details><summary>Answer</summary>`orders → billing` already exists, so calling billing's public API keeps the graph one-directional. `billing → orders` would create a cycle, meaning neither component can change or be understood independently. Instead, have `orders` publish a "refund created" event (or call a billing entry point with the data billing needs) so billing never references orders' internals.</details>

2. A teammate builds class names with `"#{type.camelize}Handler".constantize` across components and says packwerk is happy. What is the risk?
<details><summary>Answer</summary>Packwerk resolves constants statically, so dynamically built references are invisible to it. The dependency is real but undeclared, so the boundary check gives false confidence. Prefer an explicit registry where each component registers its handlers through a public API, which makes the dependency visible and checkable.</details>

---

## Quick Summary
- A modular monolith is one Rails app with components that have public APIs, private internals and one-way dependencies.
- Packwerk statically checks constant references against declared package dependencies; todo files record existing debt that should only shrink.
- Fix violations by using public APIs, moving code to the data owner, or inverting with events, not by growing the todo file.
- Navigate from route or job to data, read tests first, and use ownership metadata to find the right team.
- Static checks are evidence, not proof; dynamic lookups can hide dependencies.

## Next Steps
- Practise: `/learn:practice Working in a Modular Rails Monolith`
- Quiz: `/learn:quiz Working in a Modular Rails Monolith`
