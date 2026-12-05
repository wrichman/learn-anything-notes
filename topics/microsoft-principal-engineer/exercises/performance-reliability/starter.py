"""Retries, timeouts and a retry budget. Plain Python 3, no dependencies.

Run:  python3 starter.py
Fill in every TODO until all checks print OK. Time is simulated (no sleeping)
so the tests are fast and deterministic.
"""

import random
from typing import Callable


class TransientError(Exception):
    """e.g. timeout, 503, 429, connection reset."""


class PermanentError(Exception):
    """e.g. 400, 403, 404: retrying will not help."""


def backoff_delay(attempt: int, base: float = 0.05, cap: float = 2.0,
                  rand: Callable[[float, float], float] = random.uniform) -> float:
    """Capped exponential backoff with FULL jitter, in seconds.
    attempt=0 is the first retry. Return a value in [0, min(cap, base * 2**attempt)]."""
    # TODO
    raise NotImplementedError


class RetryBudget:
    """Allow retries only while retries <= ratio * requests (e.g. 10%).
    Prevents retries from multiplying load during an outage."""

    def __init__(self, ratio: float = 0.1, min_retries: int = 10):
        self.ratio = ratio
        self.min_retries = min_retries  # small floor so low-traffic clients can still retry
        self.requests = 0
        self.retries = 0

    def record_request(self) -> None:
        self.requests += 1

    def try_spend(self) -> bool:
        """Return True and count the retry if within budget, else False."""
        # TODO: allowed = max(min_retries, ratio * requests)
        raise NotImplementedError


class Clock:
    """Simulated clock; call(...) advances it by the attempt's duration."""

    def __init__(self) -> None:
        self.now = 0.0


def call_with_retries(op: Callable[[float], float], *, clock: Clock, budget: RetryBudget,
                      idempotent: bool, per_attempt_timeout: float, deadline: float,
                      max_attempts: int = 3,
                      rand: Callable[[float, float], float] = random.uniform) -> float:
    """Call op(timeout) -> latency. op raises TransientError/PermanentError on failure.

    Rules to implement:
      - budget.record_request() once per logical call.
      - Each attempt's timeout = min(per_attempt_timeout, time left until deadline).
        If no time is left, raise TransientError("deadline exceeded").
      - Advance clock.now by the attempt's latency (op returns it) or, when op raises
        TransientError, by that attempt's timeout (assume it timed out).
      - PermanentError: re-raise immediately, never retry.
      - Non-idempotent ops: never retry.
      - Retry only if attempts remain AND budget.try_spend() is True; sleep
        backoff_delay(retry_index, rand=rand) by advancing the clock.
      - Return the total elapsed simulated time on success.
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------- self-checks
def _check(name: str, cond: bool) -> None:
    print(("OK   " if cond else "FAIL ") + name)


def _flaky(failures: int, latency: float = 0.02):
    state = {"n": 0}

    def op(timeout: float) -> float:
        state["n"] += 1
        if state["n"] <= failures:
            raise TransientError("503")
        return latency
    return op, state


if __name__ == "__main__":
    hi = lambda a, b: b  # deterministic "max jitter"
    _check("backoff grows", backoff_delay(0, rand=hi) == 0.05 and backoff_delay(3, rand=hi) == 0.4)
    _check("backoff capped", backoff_delay(10, rand=hi) == 2.0)
    _check("backoff jitter lower bound is 0", backoff_delay(5, rand=lambda a, b: a) == 0.0)

    b = RetryBudget(ratio=0.1, min_retries=0)
    for _ in range(100):
        b.record_request()
    spent = sum(b.try_spend() for _ in range(50))
    _check("budget caps retries at 10%", spent == 10)

    op, st = _flaky(1)
    t = call_with_retries(op, clock=Clock(), budget=RetryBudget(), idempotent=True,
                          per_attempt_timeout=0.2, deadline=1.0, rand=hi)
    _check("retries a transient failure", st["n"] == 2 and abs(t - (0.2 + 0.05 + 0.02)) < 1e-9)

    op, st = _flaky(1)
    try:
        call_with_retries(op, clock=Clock(), budget=RetryBudget(), idempotent=False,
                          per_attempt_timeout=0.2, deadline=1.0, rand=hi)
        ok = False
    except TransientError:
        ok = st["n"] == 1
    _check("never retries non-idempotent ops", ok)

    def perm(timeout: float) -> float:
        raise PermanentError("404")
    try:
        call_with_retries(perm, clock=Clock(), budget=RetryBudget(), idempotent=True,
                          per_attempt_timeout=0.2, deadline=1.0, rand=hi)
        ok = False
    except PermanentError:
        ok = True
    _check("never retries permanent errors", ok)

    op, st = _flaky(10)
    try:
        call_with_retries(op, clock=Clock(), budget=RetryBudget(), idempotent=True,
                          per_attempt_timeout=0.4, deadline=0.5, max_attempts=5, rand=hi)
        ok = False
    except TransientError:
        ok = st["n"] == 2  # 0.4 used, backoff 0.05, second attempt gets only 0.05, then out of time
    _check("respects overall deadline", ok)
