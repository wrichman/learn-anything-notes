"""CI speed and reliability helpers for the developer productivity exercise.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""


def shard_wall_time(test_durations: list, shards: int, setup_s: float) -> float:
    """Return CI wall time in seconds for one run.

    Assign tests to `shards` using longest-processing-time-first:
      sort durations descending; give each test to the shard with the smallest current total.
    Wall time = setup_s + the largest shard total.
    """
    # TODO: implement
    raise NotImplementedError


def spurious_red_rate(flaky_tests: int, flake_rate: float) -> float:
    """Return the probability that a run fails because at least one flaky test
    fails spuriously (tests fail independently): 1 - (1 - flake_rate) ** flaky_tests
    """
    # TODO: implement
    raise NotImplementedError


def waiting_hours_per_day(runs_per_day: int, minutes_saved_per_run: float) -> float:
    """Upper bound on developer waiting time saved per day, in hours."""
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    durations = [8, 7, 6, 5, 4, 3, 2, 1]
    # LPT on 2 shards: 8->A(8), 7->B(7), 6->B(13), 5->A(13), 4->A(17), 3->B(16), 2->B(18), 1->A(18)
    # largest shard = 18 (total 36 split evenly)
    _check("shard_wall_time = 18 + setup 60", shard_wall_time(durations, 2, 60) == 78)
    _check("one shard = sum + setup", shard_wall_time(durations, 1, 0) == 36)
    _check("more shards than tests", shard_wall_time([5, 3], 4, 10) == 15)

    r = spurious_red_rate(200, 0.001)
    _check("200 tests at 0.1% -> ~18%", abs(r - 0.1814) < 0.001)
    _check("no flaky tests -> 0", spurious_red_rate(0, 0.01) == 0)

    _check("3000 runs x 8 min = 400 h", abs(waiting_hours_per_day(3000, 8) - 400) < 1e-9)
