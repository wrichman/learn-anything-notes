"""Capacity and partition-key helpers for the telemetry ingestion design.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""
import math


def peak_rps(devices: int, interval_s: float, peak_factor: float, growth: float) -> float:
    """Return peak requests/second after growth.

    average = devices / interval_s; peak = average * peak_factor * growth
    """
    # TODO: implement
    raise NotImplementedError


def instances_needed(peak: float, per_instance_rps: float, zones: int, tolerate_zone_loss: int = 1) -> int:
    """Return TOTAL instances across all zones so that the surviving zones
    (zones - tolerate_zone_loss) can carry the full peak.

    Instances are spread evenly, so round up to a multiple of `zones`.
    """
    # TODO: implement
    raise NotImplementedError


def pick_partition_key(candidates: dict) -> str:
    """candidates maps key name -> dict with:
        'cardinality': number of distinct values
        'max_share':   largest fraction of traffic on a single value (0..1)
    Return the candidate with the lowest max_share; break ties by highest cardinality.
    Reject (skip) any candidate whose max_share exceeds 0.05.
    Raise ValueError if none qualify.
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    p = peak_rps(2_000_000, 60, 1.8, 2.0)
    _check("peak_rps ~ 120k", abs(p - 120_000) < 1)

    n = instances_needed(120_000, 1_500, zones=3)
    # survivors (2 zones) must carry 120k -> 80 instances over 2 zones -> 40 per zone -> 120 total
    _check("instances_needed = 120", n == 120)
    _check("instances divisible by zones", n % 3 == 0)

    keys = {
        "customerId": {"cardinality": 5_000, "max_share": 0.20},
        "deviceId": {"cardinality": 2_000_000, "max_share": 0.000001},
        "region": {"cardinality": 30, "max_share": 0.25},
    }
    _check("pick deviceId", pick_partition_key(keys) == "deviceId")

    try:
        pick_partition_key({"region": {"cardinality": 30, "max_share": 0.25}})
        _check("raises when nothing qualifies", False)
    except ValueError:
        _check("raises when nothing qualifies", True)
