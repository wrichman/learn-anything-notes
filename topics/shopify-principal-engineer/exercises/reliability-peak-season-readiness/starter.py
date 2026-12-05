"""Peak-season capacity helpers for the checkout-completion path.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""


def peak_target(last_peak: float, growth: float, safety_factor: float) -> float:
    """Return the capacity target for this year's peak.

    target = last_peak * growth * safety_factor
    """
    # TODO: implement
    raise NotImplementedError


def binding_constraint(tiers: dict) -> tuple:
    """tiers maps tier name -> maximum sustainable requests/second.

    Return (name, ceiling) for the tier with the LOWEST ceiling.
    Raise ValueError if tiers is empty.
    """
    # TODO: implement
    raise NotImplementedError


def sustained_capacity(results: list, p99_slo_ms: float, max_error_rate: float) -> float:
    """results is a list of load-test steps (rps, p99_ms, error_rate), in any order.

    Return the highest rps whose step meets BOTH p99_ms <= p99_slo_ms and
    error_rate <= max_error_rate, considering steps in ascending rps order and
    STOPPING at the first step that fails (capacity above a failing step is not trusted).
    Return 0 if the lowest step already fails.
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    target = peak_target(40_000, 1.3, 1.5)
    _check("peak_target = 78,000", abs(target - 78_000) < 1e-6)

    tiers = {
        "web_workers": 150_000,
        "background_jobs": 95_000,
        "db_primary_writes": 70_000,
        "cache": 400_000,
        "payment_gateway_quota": 85_000,
    }
    name, ceiling = binding_constraint(tiers)
    _check("binding constraint is db_primary_writes", name == "db_primary_writes" and ceiling == 70_000)
    _check("fleet-wide gap detected", ceiling < target)

    hottest_shard_load = target * 0.18
    _check("hottest shard exceeds 12k ceiling", hottest_shard_load > 12_000)

    try:
        binding_constraint({})
        _check("empty tiers raises", False)
    except ValueError:
        _check("empty tiers raises", True)

    results = [
        (60_000, 260, 0.003),
        (20_000, 180, 0.001),
        (70_000, 420, 0.004),
        (40_000, 210, 0.002),
        (80_000, 900, 0.030),
        (90_000, 250, 0.002),  # noisy step above a failure: must not count
    ]
    _check("sustained capacity = 60,000", sustained_capacity(results, 300, 0.01) == 60_000)
    _check("strict SLO -> 20,000", sustained_capacity(results, 200, 0.01) == 20_000)
    _check("impossible SLO -> 0", sustained_capacity(results, 100, 0.01) == 0)
