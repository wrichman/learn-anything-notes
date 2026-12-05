"""Weekly ops metrics for a COE and operational review.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""
from datetime import date

# Four weeks of data for the payments authorisation service (illustrative numbers).
WEEKS = [
    {"week": "W1", "good": 99_990_000, "total": 100_000_000, "pages": 6, "p99_ms": 118},
    {"week": "W2", "good": 99_985_000, "total": 100_000_000, "pages": 8, "p99_ms": 124},
    {"week": "W3", "good": 99_980_000, "total": 100_000_000, "pages": 9, "p99_ms": 131},
    {"week": "W4", "good": 99_700_000, "total": 100_000_000, "pages": 14, "p99_ms": 139},
]

# Incidents: minutes from start of impact to detection, and to mitigation.
INCIDENTS = [
    {"id": "I1", "detect_min": 4, "mitigate_min": 18},
    {"id": "I2", "detect_min": 25, "mitigate_min": 52},
    {"id": "I3", "detect_min": 7, "mitigate_min": 21},
]

ACTION_ITEMS = [
    {"id": "A1", "due": date(2026, 11, 20), "done": True},
    {"id": "A2", "due": date(2026, 11, 28), "done": False},
    {"id": "A3", "due": date(2026, 12, 10), "done": False},
    {"id": "A4", "due": date(2026, 12, 1), "done": False},
]


def availability(good: int, total: int) -> float:
    """Return availability as a percentage (0-100). Raise ValueError if total <= 0."""
    # TODO: implement
    raise NotImplementedError


def mean_minutes(incidents: list, field: str) -> float:
    """Return the mean of incidents[i][field]. Raise ValueError on an empty list."""
    # TODO: implement
    raise NotImplementedError


def overdue_items(items: list, today: date) -> list:
    """Return ids of items not done whose due date is strictly before today, sorted by due date."""
    # TODO: implement
    raise NotImplementedError


def week_over_week_change(weeks: list, field: str) -> list:
    """Return the percentage change of `field` from each week to the next,
    rounded to 1 decimal place. len(result) == len(weeks) - 1.
    Example: 100 -> 110 gives 10.0
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    a = [availability(w["good"], w["total"]) for w in WEEKS]
    _check("W1 availability 99.99%", abs(a[0] - 99.99) < 1e-9)
    _check("W4 availability 99.7%", abs(a[3] - 99.7) < 1e-9)
    try:
        availability(0, 0)
        _check("availability rejects total 0", False)
    except ValueError:
        _check("availability rejects total 0", True)

    _check("mean time to detect = 12.0", abs(mean_minutes(INCIDENTS, "detect_min") - 12.0) < 1e-9)
    _check("mean time to mitigate = 30.33", abs(mean_minutes(INCIDENTS, "mitigate_min") - 30.333) < 0.01)

    _check("overdue = A2, A4", overdue_items(ACTION_ITEMS, date(2026, 12, 5)) == ["A2", "A4"])

    _check("p99 trend", week_over_week_change(WEEKS, "p99_ms") == [5.1, 5.6, 6.1])
    _check("pages trend", week_over_week_change(WEEKS, "pages") == [33.3, 12.5, 55.6])
