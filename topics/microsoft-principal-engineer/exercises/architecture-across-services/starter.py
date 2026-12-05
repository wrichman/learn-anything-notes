"""
Architecture Across Services: zero-downtime migration starter.

You are moving tenant settings from OldStore to NewStore using
expand -> dual-write -> backfill -> verify (shadow read) -> flip reads -> contract.

Run:  python3 starter.py
All self-checks print PASS when the TODOs are done. No dependencies.
"""

from dataclasses import dataclass, field


@dataclass
class Record:
    tenant_id: str
    value: str
    version: int  # monotonically increasing per tenant; use it, not wall-clock time


class Store:
    def __init__(self, name):
        self.name = name
        self.rows = {}
        self.fail_writes = False

    def get(self, tenant_id):
        return self.rows.get(tenant_id)

    def put(self, rec: Record):
        if self.fail_writes:
            raise IOError(f"{self.name} write failed")
        self.rows[rec.tenant_id] = rec


@dataclass
class Flags:
    write_new: bool = False      # P2 dual-write
    shadow_read: bool = False    # P4 verify
    read_new: bool = False       # P5 flip reads
    new_is_source: bool = False  # P6 flip source of truth


@dataclass
class Metrics:
    mismatches: list = field(default_factory=list)
    new_write_failures: int = 0


class SettingsRepository:
    def __init__(self, old: Store, new: Store, flags: Flags):
        self.old, self.new, self.flags, self.metrics = old, new, flags, Metrics()

    def write(self, rec: Record):
        """
        TODO 1 (dual-write):
        - The source of truth write must succeed or the call fails.
        - While old is source of truth, a failed write to new must NOT fail the
          customer request: count it in metrics.new_write_failures (backfill and
          verification will repair it).
        - When flags.new_is_source is True, new is authoritative; keep writing old
          as well so rollback stays a flag flip.
        - Writes must be idempotent and must never overwrite a higher version
          (out-of-order retries happen).
        """
        self.old.put(rec)  # replace this naive implementation

    def read(self, tenant_id):
        """
        TODO 2 (shadow read + read flip):
        - If flags.read_new: return the new store's record.
        - Otherwise return the old record; if flags.shadow_read, also read new and
          append tenant_id to metrics.mismatches when value/version differ.
        """
        return self.old.get(tenant_id)


def backfill(old: Store, new: Store, checkpoint: dict, batch_size=2, max_batches=None):
    """
    TODO 3 (backfill):
    - Copy old -> new in sorted tenant_id order, batch_size at a time.
    - Store the last processed tenant_id in checkpoint["last"] after each batch so
      the job can resume after a crash (max_batches simulates a stop).
    - Never overwrite a record in new that has a higher or equal version (live
      dual-writes may already be newer).
    """
    pass


# ----------------------------- self-checks -----------------------------
def check(name, fn):
    try:
        cond = bool(fn())
    except Exception:
        cond = False
    print(("PASS " if cond else "FAIL ") + name)
    return cond


def main():
    ok = True
    old, new, flags = Store("old"), Store("new"), Flags()
    repo = SettingsRepository(old, new, flags)

    # Pre-existing data only in old store.
    for i, t in enumerate(["t1", "t2", "t3", "t4", "t5"]):
        old.put(Record(t, f"v{i}", 1))

    flags.write_new = True
    repo.write(Record("t2", "updated", 2))
    ok &= check("dual-write reaches new store", lambda: new.get("t2") and new.get("t2").version == 2)

    new.fail_writes = True
    try:
        repo.write(Record("t3", "x", 2))
        ok &= check("new-store failure does not fail request", lambda: True)
    except IOError:
        ok &= check("new-store failure does not fail request", lambda: False)
    ok &= check("new-store failure counted", lambda: repo.metrics.new_write_failures == 1)
    new.fail_writes = False

    repo.write(Record("t2", "stale-retry", 1))
    ok &= check("stale retry does not overwrite", lambda: old.get("t2").value == "updated"
                and new.get("t2") is not None and new.get("t2").value == "updated")

    cp = {}
    backfill(old, new, cp, batch_size=2, max_batches=1)
    ok &= check("backfill checkpoints", lambda: cp.get("last") == "t2")
    backfill(old, new, cp, batch_size=2)
    ok &= check("backfill resumes and completes", lambda: all(new.get(t) for t in old.rows))
    ok &= check("backfill keeps newer dual-written data", lambda: new.get("t2").value == "updated")

    flags.shadow_read = True
    new.rows["t5"] = Record("t5", "corrupt", 1)
    val = repo.read("t5")
    ok &= check("shadow read returns old value", lambda: val is not None and val.value == "v4")
    ok &= check("shadow read logs mismatch", lambda: repo.metrics.mismatches == ["t5"])

    flags.read_new = True
    ok &= check("read flip serves new store", lambda: repo.read("t2").value == "updated")

    print("\nALL PASS" if ok else "\nSome checks failed: finish the TODOs.")


if __name__ == "__main__":
    main()
