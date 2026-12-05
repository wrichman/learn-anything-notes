"""
Navigating & Debugging a Large Codebase -- starter

A tiny slice of a resource provider. Customers report intermittent
409 Conflict errors on tag updates since build 1.42 rolled out.

Run:  python3 starter.py
No dependencies. Work through the TODOs until every check prints PASS.
"""

import itertools

# ---------------------------------------------------------------------------
# "Production" code (pretend this is buried in a much larger repo)
# ---------------------------------------------------------------------------

_etag_counter = itertools.count(1)


class ConflictError(Exception):
    """Maps to HTTP 409 at the API layer."""


class ResourceStore:
    def __init__(self):
        self._items = {}  # id -> (data: dict, etag: str)

    def get(self, rid):
        data, etag = self._items[rid]
        return dict(data), etag

    def put(self, rid, data, if_match=None):
        if rid in self._items and if_match is not None:
            _, current = self._items[rid]
            if current != if_match:
                raise ConflictError(f"ETag mismatch for {rid}")
        self._items[rid] = (dict(data), f"etag-{next(_etag_counter)}")


def update_tags(store, rid, new_tags):
    """API handler: read-modify-write with optimistic concurrency."""
    data, etag = store.get(rid)
    data["tags"] = {**data.get("tags", {}), **new_tags}
    store.put(rid, data, if_match=etag)


def reconcile(store, rid, desired_sku):
    """Background job (interval shortened in build 1.42).
    Ensures the resource's SKU matches the billing system."""
    data, etag = store.get(rid)
    data["sku"] = desired_sku
    store.put(rid, data, if_match=etag)


# ---------------------------------------------------------------------------
# Telemetry sample (what a KQL query over request logs might return)
# ---------------------------------------------------------------------------

REQUEST_LOG = [
    # (build, operation, http_status)
    *[("1.41", "PutResourceTags", 200)] * 995,
    *[("1.41", "PutResourceTags", 409)] * 5,
    *[("1.42", "PutResourceTags", 200)] * 958,
    *[("1.42", "PutResourceTags", 409)] * 42,
]


def conflict_rate_by_build(log):
    """TODO 1: return {build: percent_of_PutResourceTags_requests_that_were_409},
    rounded to 1 decimal place. e.g. {"1.41": 0.5, ...}"""
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Repro
# ---------------------------------------------------------------------------

def repro_interleaving():
    """TODO 2: reproduce the customer's bug deterministically.
    Simulate: the client GETs the resource, the reconciliation job runs
    (with the SKU it already has), then the client PUTs with the ETag it read.
    Return True if the client's write raised ConflictError, else False.
    (Do NOT call update_tags directly -- inline its read and write so you can
    run reconcile() between them.)"""
    store = ResourceStore()
    store.put("r1", {"sku": "Standard", "tags": {}})
    raise NotImplementedError


# TODO 3: fix the root cause in reconcile() (not in update_tags, and not by
# removing the ETag check). Hint: what does the job write when nothing changed?


# ---------------------------------------------------------------------------
# Self-checks
# ---------------------------------------------------------------------------

def check(name, fn):
    try:
        fn()
        print(f"PASS  {name}")
    except NotImplementedError:
        print(f"TODO  {name}")
    except AssertionError as e:
        print(f"FAIL  {name}: {e}")


def t_rates():
    rates = conflict_rate_by_build(REQUEST_LOG)
    assert rates == {"1.41": 0.5, "1.42": 4.2}, rates


def t_repro_runs():
    # Before your fix this should be True; after your fix, False.
    result = repro_interleaving()
    assert isinstance(result, bool), "repro_interleaving must return a bool"


def t_fixed():
    assert repro_interleaving() is False, "client write still conflicts after a no-op reconcile"


def t_real_changes_still_written():
    store = ResourceStore()
    store.put("r2", {"sku": "Basic"})
    reconcile(store, "r2", "Standard")
    assert store.get("r2")[0]["sku"] == "Standard", "reconcile must still apply real SKU changes"


def t_etag_check_still_enforced():
    store = ResourceStore()
    store.put("r3", {"sku": "Basic"})
    _, etag = store.get("r3")
    store.put("r3", {"sku": "Premium"})
    try:
        store.put("r3", {"sku": "Basic"}, if_match=etag)
    except ConflictError:
        return
    raise AssertionError("stale ETag must still raise ConflictError")


if __name__ == "__main__":
    check("conflict rate by build", t_rates)
    check("repro returns a bool", t_repro_runs)
    check("no-op reconcile no longer causes 409", t_fixed)
    check("real SKU changes still written", t_real_changes_still_written)
    check("optimistic concurrency still enforced", t_etag_check_still_enforced)
