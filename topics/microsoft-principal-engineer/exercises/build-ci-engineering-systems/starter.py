"""
Build, CI & Engineering Systems -- starter: flaky test triage

Your team's PR pipeline is "randomly red". Below is test-result history
exported from the pipeline (one row per test per run). Write the triage logic
that separates flaky tests from genuinely broken ones.

Run:  python3 starter.py
No dependencies. Complete the TODOs until every check prints PASS.
"""

# (run_id, commit, test_name, outcome) -- outcome is "pass" or "fail"
HISTORY = [
    # commit c1: same code, two runs (a retry)
    (1, "c1", "OrderTests.ProcessesExpiredHolds", "fail"),
    (2, "c1", "OrderTests.ProcessesExpiredHolds", "pass"),
    (1, "c1", "OrderTests.CreatesOrder", "pass"),
    (2, "c1", "OrderTests.CreatesOrder", "pass"),
    (1, "c1", "BillingTests.RoundsCurrency", "pass"),
    (2, "c1", "BillingTests.RoundsCurrency", "pass"),
    # commit c2: a real regression in billing
    (3, "c2", "OrderTests.ProcessesExpiredHolds", "pass"),
    (3, "c2", "OrderTests.CreatesOrder", "pass"),
    (3, "c2", "BillingTests.RoundsCurrency", "fail"),
    (4, "c2", "OrderTests.ProcessesExpiredHolds", "pass"),
    (4, "c2", "OrderTests.CreatesOrder", "pass"),
    (4, "c2", "BillingTests.RoundsCurrency", "fail"),
    # commit c3
    (5, "c3", "OrderTests.ProcessesExpiredHolds", "pass"),
    (6, "c3", "OrderTests.ProcessesExpiredHolds", "fail"),
    (5, "c3", "CacheTests.EvictsOldest", "fail"),
    (6, "c3", "CacheTests.EvictsOldest", "pass"),
    (5, "c3", "OrderTests.CreatesOrder", "pass"),
    (6, "c3", "OrderTests.CreatesOrder", "pass"),
]


def pass_rate(history, test_name):
    """TODO 1: percentage of runs of test_name that passed, rounded to 1 dp."""
    raise NotImplementedError


def flaky_tests(history):
    """TODO 2: a test is flaky if, on the SAME commit, it both passed and failed.
    Return a sorted list of flaky test names."""
    raise NotImplementedError


def consistently_failing(history):
    """TODO 3: tests that failed on every run of at least one commit
    (and never passed on that commit) -- likely real breaks, not flakiness.
    Return a sorted list."""
    raise NotImplementedError


# TODO 4 (written, not code): for OrderTests.ProcessesExpiredHolds, whose body
# is shown below, explain the probable cause and rewrite it to be deterministic.
FLAKY_TEST_SOURCE = '''
def test_processes_expired_holds():
    hold = create_hold(expires_in_ms=100)
    time.sleep(0.15)
    process_expired_holds()
    assert hold.status == "released"
'''


def check(name, fn):
    try:
        fn()
        print(f"PASS  {name}")
    except NotImplementedError:
        print(f"TODO  {name}")
    except AssertionError as e:
        print(f"FAIL  {name}: {e}")


def t_pass_rate():
    assert pass_rate(HISTORY, "OrderTests.ProcessesExpiredHolds") == 66.7
    assert pass_rate(HISTORY, "OrderTests.CreatesOrder") == 100.0


def t_flaky():
    got = flaky_tests(HISTORY)
    assert got == ["CacheTests.EvictsOldest", "OrderTests.ProcessesExpiredHolds"], got


def t_broken():
    got = consistently_failing(HISTORY)
    assert got == ["BillingTests.RoundsCurrency"], got


if __name__ == "__main__":
    check("pass rate", t_pass_rate)
    check("flaky detection", t_flaky)
    check("real failures are not called flaky", t_broken)
