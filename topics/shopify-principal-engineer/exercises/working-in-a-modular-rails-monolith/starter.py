"""A tiny packwerk-style dependency checker.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.

Data shapes
  packages:   dict  package name -> list of declared dependency package names
  constants:  dict  constant name (e.g. "Inventory::StockLevel") -> package that defines it
  references: list of (referencing_package, constant_name, "file:line")
  todo:       set of (referencing_package, constant_name) already recorded as known debt
"""


def find_violations(packages: dict, constants: dict, references: list) -> list:
    """Return a list of (referencing_package, constant_name, location) for every
    reference where:
      - the constant is defined in a DIFFERENT package, and
      - that package is NOT in the referencing package's declared dependencies.
    Ignore references to constants that are not in `constants` (e.g. core Ruby).
    Keep the order of `references`.
    """
    # TODO: implement
    raise NotImplementedError


def new_violations(violations: list, todo: set) -> list:
    """Return only violations whose (referencing_package, constant_name) pair is
    not already in `todo`. CI fails if this list is non-empty."""
    # TODO: implement
    raise NotImplementedError


def find_cycle(packages: dict):
    """Return one dependency cycle as a list of package names that starts and
    ends with the same package (e.g. ["orders", "billing", "orders"]), or None
    if the graph is acyclic. Visit packages in sorted order so the result is
    deterministic."""
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    packages = {
        "orders": ["inventory", "billing"],
        "inventory": [],
        "billing": ["orders"],
        "loyalty": ["customers"],
        "customers": [],
    }
    constants = {
        "Inventory::StockLevel": "inventory",
        "Inventory": "inventory",
        "Billing::Invoice": "billing",
        "Orders::Order": "orders",
        "Loyalty::Tier": "loyalty",
        "Loyalty": "loyalty",
        "Customers::Customer": "customers",
    }
    references = [
        ("orders", "Inventory", "orders/presenter.rb:4"),
        ("orders", "Loyalty::Tier", "orders/presenter.rb:9"),
        ("orders", "String", "orders/presenter.rb:10"),
        ("billing", "Orders::Order", "billing/invoice.rb:12"),
        ("inventory", "Orders::Order", "inventory/reserve.rb:3"),
        ("orders", "Orders::Order", "orders/order.rb:1"),
    ]
    todo = {("inventory", "Orders::Order")}

    v = find_violations(packages, constants, references)
    _check("two violations found", [(p, c) for p, c, _ in v] == [
        ("orders", "Loyalty::Tier"),
        ("inventory", "Orders::Order"),
    ])
    _check("location kept", v[0][2] == "orders/presenter.rb:9")

    nv = new_violations(v, todo)
    _check("only loyalty is new", [(p, c) for p, c, _ in nv] == [("orders", "Loyalty::Tier")])

    packages_fixed = dict(packages, orders=["inventory", "billing", "loyalty"])
    _check("declaring the dependency clears it",
           new_violations(find_violations(packages_fixed, constants, references), todo) == [])

    _check("cycle found", find_cycle(packages) == ["billing", "orders", "billing"])
    _check("acyclic graph", find_cycle(dict(packages, billing=[])) is None)
