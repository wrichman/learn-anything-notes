"""Shuffle sharding, static stability and throttling helpers.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""
import math


def combinations(n: int, k: int) -> int:
    """Return C(n, k): the number of distinct k-host shuffle shards from n hosts.

    Do not use math.comb; compute it yourself (e.g. multiplicative formula).
    Return 0 if k > n or k < 0.
    """
    # TODO: implement
    raise NotImplementedError


def full_overlap_probability(n: int, k: int) -> float:
    """Probability that another tenant, with a uniformly random k-of-n shard,
    has exactly the same shard as a given tenant: 1 / C(n, k).
    """
    # TODO: implement
    raise NotImplementedError


def statically_stable_hosts(peak: float, per_host: float, zones: int, margin: float = 0.0) -> int:
    """Return TOTAL hosts across `zones` AZs so that after losing ONE AZ,
    the surviving zones carry peak * (1 + margin) with no scaling.

    Hosts are spread evenly: compute hosts needed on the survivors, round up
    per zone, then multiply by `zones`.
    """
    # TODO: implement
    raise NotImplementedError


class TokenBucket:
    """Per-tenant token bucket.

    rate:  tokens added per second
    burst: maximum tokens held (bucket starts full)
    allow(now) is called with a monotonically increasing time in seconds.
    It refills tokens for the elapsed time (capped at burst), then if at least
    one token is available consumes one and returns True, else returns False.
    """

    def __init__(self, rate: float, burst: float):
        self.rate = rate
        self.burst = burst
        self.tokens = burst
        self.last = None

    def allow(self, now: float) -> bool:
        # TODO: implement
        raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    _check("C(8,2) = 28", combinations(8, 2) == 28)
    _check("C(60,4) = 487,635", combinations(60, 4) == 487_635)
    _check("C(3,5) = 0", combinations(3, 5) == 0)

    _check("P(overlap 8,2) = 1/28", abs(full_overlap_probability(8, 2) - 1 / 28) < 1e-12)

    # 24,000 RPS, 750/host, 3 AZs, 20% margin:
    # survivors need 28,800 / 750 = 38.4 -> 39 hosts over 2 AZs -> 20 per AZ -> 60 total
    _check("static stability = 60", statically_stable_hosts(24_000, 750, 3, 0.20) == 60)
    # no margin: 32 hosts over 2 AZs -> 16 per AZ -> 48 total
    _check("static stability no margin = 48", statically_stable_hosts(24_000, 750, 3) == 48)

    b = TokenBucket(rate=2, burst=3)
    first = [b.allow(0.0) for _ in range(4)]
    _check("burst of 3 then throttle", first == [True, True, True, False])
    _check("refills 1 token after 0.5 s", b.allow(0.5) is True)
    _check("no token left at 0.5 s", b.allow(0.5) is False)
    _check("never exceeds burst after long idle", [b.allow(100.0) for _ in range(4)] == [True, True, True, False])
