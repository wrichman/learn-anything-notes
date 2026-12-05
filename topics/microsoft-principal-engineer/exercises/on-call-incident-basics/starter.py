"""On-Call & Incident Basics: triage from request logs.

Run: python3 starter.py   (standard library only)
Generates sample-logs.csv on first run, then analyses it.
"""
import csv
import os
import random
from collections import defaultdict
from datetime import datetime, timedelta

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample-logs.csv")
START = datetime(2026, 12, 5, 1, 0)


def generate():
    rng = random.Random(7)
    with open(LOG, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["timestamp", "build", "status", "latency_ms"])
        for i in range(12000):
            ts = START + timedelta(seconds=i * 0.6)  # 01:00 -> 03:00
            # build 7.3.1 reaches 40% of instances from 02:10
            build = "7.3.1" if ts >= datetime(2026, 12, 5, 2, 10) and rng.random() < 0.4 else "7.3.0"
            latency = rng.gauss(180, 40)
            status = 200
            # tax-service TTL change at 02:35 slows ALL builds
            if ts >= datetime(2026, 12, 5, 2, 35):
                latency += rng.expovariate(1 / 900)
                if rng.random() < 0.03:
                    status = 504
            w.writerow([ts.isoformat(), build, status, max(5, int(latency))])


def load():
    with open(LOG) as f:
        return [
            {"ts": datetime.fromisoformat(r["timestamp"]), "build": r["build"],
             "status": int(r["status"]), "latency_ms": int(r["latency_ms"])}
            for r in csv.DictReader(f)
        ]


def bucket(ts, minutes=10):
    return ts.replace(minute=ts.minute - ts.minute % minutes, second=0, microsecond=0)


def p99(values):
    # TODO: return the 99th percentile (nearest-rank) of a non-empty list
    raise NotImplementedError


def summarise(rows):
    """TODO: return {(bucket_start, build): {"count", "p99", "error_pct"}}
    error_pct = percentage of rows with status >= 500, rounded to 2 dp."""
    raise NotImplementedError


def onset(summary, p99_threshold_ms=2000):
    """TODO: return the earliest bucket_start where ANY build's p99 exceeds the threshold, or None."""
    raise NotImplementedError


if __name__ == "__main__":
    if not os.path.exists(LOG):
        generate()
    rows = load()

    assert p99(list(range(1, 101))) == 99
    assert p99([5]) == 5

    s = summarise(rows)
    for (b, build), v in sorted(s.items()):
        print(f"{b:%H:%M} {build}  n={v['count']:5d}  p99={v['p99']:6d}ms  err={v['error_pct']:5.2f}%")

    start = onset(s)
    print("Onset bucket:", start)
    assert start is not None and start.strftime("%H:%M") == "02:30", "onset should be the 02:30 bucket"
    # Scoping check: both builds degrade after onset (so: is it 'us'?)
    after = [v["p99"] for (b, build), v in s.items() if b >= datetime(2026, 12, 5, 2, 40)]
    assert all(x > 2000 for x in after), "expected all builds degraded after 02:40"
    print("All checks passed. Now write your triage notes.")
