"""SLO math and burn-rate paging. Plain Python 3, no dependencies.

Run:  python3 starter.py
Fill in every TODO until all checks print OK.
"""

from dataclasses import dataclass


@dataclass
class Window:
    """Counts of events observed in a time window."""
    good: int
    total: int


def sli(window: Window) -> float:
    """Fraction of good events. An empty window counts as fully good (1.0)."""
    # TODO: return good / total, handling total == 0
    raise NotImplementedError


def error_budget_minutes(slo: float, window_days: int) -> float:
    """Allowed 'bad minutes' for a time-based SLO over the window."""
    # TODO: (1 - slo) * minutes in window
    raise NotImplementedError


def error_budget_remaining(slo: float, period: Window) -> float:
    """Fraction of the error budget still unspent for the whole SLO period
    (1.0 = untouched, 0.0 = exactly spent, negative = blown)."""
    # TODO: allowed_bad = (1 - slo) * total; actual_bad = total - good
    raise NotImplementedError


def burn_rate(slo: float, window: Window) -> float:
    """Observed error rate divided by the budgeted error rate (1 - slo)."""
    # TODO
    raise NotImplementedError


def should_page(slo: float, long_window: Window, short_window: Window,
                threshold: float = 14.0) -> bool:
    """Page only if BOTH the long and short windows burn faster than threshold.
    The long window filters blips; the short one stops paging once recovered."""
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------- self-checks
def _close(a: float, b: float, tol: float = 1e-6) -> bool:
    return abs(a - b) <= tol


def _check(name: str, cond: bool) -> None:
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    SLO = 0.999
    _check("sli basic", _close(sli(Window(good=999, total=1000)), 0.999))
    _check("sli empty window", sli(Window(good=0, total=0)) == 1.0)
    _check("budget 99.9% over 28d ~= 40.32 min",
           _close(error_budget_minutes(SLO, 28), 40.32, 0.01))
    _check("budget remaining half spent",
           _close(error_budget_remaining(SLO, Window(good=999_500, total=1_000_000)), 0.5))
    _check("burn rate 1.0 at exactly budget",
           _close(burn_rate(SLO, Window(good=999, total=1000)), 1.0))
    _check("burn rate 20x",
           _close(burn_rate(SLO, Window(good=980, total=1000)), 20.0))
    # 2% errors in both windows -> 20x burn -> page
    _check("pages on sustained burn",
           should_page(SLO, Window(9_800, 10_000), Window(980, 1_000)) is True)
    # long window burning but already recovered in the short window -> no page
    _check("no page after recovery",
           should_page(SLO, Window(9_800, 10_000), Window(1_000, 1_000)) is False)
    # short blip only -> no page
    _check("no page on short blip",
           should_page(SLO, Window(9_990, 10_000), Window(950, 1_000)) is False)
