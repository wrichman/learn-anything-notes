"""Load math, admission control and pod placement for a flash-sale design.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""


def db_reads_per_sec(rps: float, cache_hit_rate: float) -> float:
    """Requests that miss the cache reach the database: rps * (1 - hit_rate)."""
    # TODO: implement
    raise NotImplementedError


class TokenBucket:
    """Admission control: at most `capacity` burst, refilling at `rate` tokens/second.

    The bucket starts full. allow(now) refills based on seconds elapsed since the
    previous call (or since `start` for the first call), caps tokens at capacity,
    then admits (returns True and spends one token) if at least 1 token is
    available, otherwise returns False.
    """

    def __init__(self, rate: float, capacity: float, start: float = 0.0):
        self.rate = rate
        self.capacity = capacity
        self.tokens = capacity
        self.last = start

    def allow(self, now: float) -> bool:
        # TODO: implement
        raise NotImplementedError


def place_shops(shop_loads: dict, pods: int, pod_capacity: float) -> dict:
    """Greedy placement: sort shops by load descending (ties by shop id ascending),
    assign each to the pod with the lowest current total load (ties: lowest pod index).
    Return {pod_index: [shop_ids in assignment order]} for pod_index in range(pods).
    Raise ValueError if any pod's total load exceeds pod_capacity.
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    _check("96% hit rate on 50k RPS -> 2k DB reads/s", abs(db_reads_per_sec(50_000, 0.96) - 2_000) < 1e-6)
    _check("99% hit rate on 50k RPS -> 500 DB reads/s", abs(db_reads_per_sec(50_000, 0.99) - 500) < 1e-6)

    tb = TokenBucket(rate=400, capacity=800)
    burst = sum(tb.allow(0.0) for _ in range(1_000))
    _check("burst admits exactly capacity", burst == 800)
    _check("empty bucket rejects", tb.allow(0.0) is False)
    after_half_second = sum(tb.allow(0.5) for _ in range(1_000))
    _check("refills at rate (200 after 0.5 s)", after_half_second == 200)
    tb2 = TokenBucket(rate=400, capacity=800)
    tb2.tokens = 0
    _check("caps at capacity after long idle", sum(tb2.allow(100.0) for _ in range(2_000)) == 800)

    loads = {"hot-shop": 900, "a": 300, "b": 300, "c": 200, "d": 200, "e": 100}
    placed = place_shops(loads, pods=3, pod_capacity=1_000)
    _check("hot shop alone on pod 0", placed[0] == ["hot-shop"])
    totals = {p: sum(loads[s] for s in shops) for p, shops in placed.items()}
    _check("every shop placed once", sorted(s for v in placed.values() for s in v) == sorted(loads))
    _check("no pod over capacity", max(totals.values()) <= 1_000)
    _check("greedy result", placed == {0: ["hot-shop"], 1: ["a", "c", "e"], 2: ["b", "d"]})
    try:
        place_shops({"x": 1_500}, pods=2, pod_capacity=1_000)
        _check("raises when a pod is over capacity", False)
    except ValueError:
        _check("raises when a pod is over capacity", True)
