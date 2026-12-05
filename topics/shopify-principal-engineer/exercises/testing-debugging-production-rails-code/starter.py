"""Small tools for flaky-test triage and log/trace reading.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""
import re


def classify_tests(runs: list) -> dict:
    """runs: list of (test_name, commit_sha, passed: bool) in chronological order.

    Return {test_name: status} where status is:
      "flaky"   if ANY commit has both a pass and a fail for that test
      "failing" if not flaky and the most recent run of that test failed
      "passing" otherwise
    """
    # TODO: implement
    raise NotImplementedError


def parse_log_line(line: str) -> dict:
    """Parse a structured key=value log line into a dict of strings.
    Values may be bare (no spaces) or double-quoted (may contain spaces).

    'request_id=7f3c path=/admin/orders msg="export started" duration_ms=4210'
      -> {"request_id": "7f3c", "path": "/admin/orders", "msg": "export started", "duration_ms": "4210"}
    """
    # TODO: implement
    raise NotImplementedError


def find_repeated_queries(spans: list, threshold: int) -> list:
    """spans: list of dicts with key "sql" (other keys ignored).

    Normalise each SQL string: replace single-quoted strings and integer/decimal
    numbers with '?', collapse runs of whitespace to one space, strip.
    Return [(normalised_sql, count)] for every shape seen at least `threshold`
    times, sorted by count descending, then by sql ascending.
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    runs = [
        ("RefundServiceTest#test_partial_refund_updates_balance", "a1", True),
        ("RefundServiceTest#test_partial_refund_updates_balance", "a1", False),
        ("RefundServiceTest#test_partial_refund_updates_balance", "b2", True),
        ("OrderTest#test_total", "a1", True),
        ("OrderTest#test_total", "b2", False),
        ("OrderTest#test_total", "b2", False),
        ("TagTest#test_normalises_case", "a1", False),
        ("TagTest#test_normalises_case", "b2", True),
    ]
    status = classify_tests(runs)
    _check("refund test is flaky", status["RefundServiceTest#test_partial_refund_updates_balance"] == "flaky")
    _check("order test is failing (consistent on b2)", status["OrderTest#test_total"] == "failing")
    _check("tag test is passing (fixed on b2)", status["TagTest#test_normalises_case"] == "passing")

    line = 'level=info request_id=7f3c shop_id=1042 path=/admin/orders/export msg="export finished" duration_ms=4210 db_ms=3890'
    rec = parse_log_line(line)
    _check("parses bare values", rec["request_id"] == "7f3c" and rec["db_ms"] == "3890")
    _check("parses quoted values", rec["msg"] == "export finished")
    _check("all keys present", len(rec) == 7)

    spans = [{"name": "sql", "sql": "SELECT * FROM orders WHERE shop_id = 1042 LIMIT 250"}]
    spans += [{"name": "sql", "sql": f"SELECT * FROM  line_items WHERE order_id = {1000 + i}"} for i in range(250)]
    spans += [{"name": "sql", "sql": f"SELECT * FROM tags WHERE taggable_type = 'Order' AND taggable_id = {1000 + i}"} for i in range(250)]
    spans += [{"name": "sql", "sql": "SELECT * FROM shops WHERE id = 1042"}]
    rep = find_repeated_queries(spans, threshold=10)
    _check("two repeated shapes", len(rep) == 2)
    _check("normalised line_items shape", ("SELECT * FROM line_items WHERE order_id = ?", 250) in rep)
    _check("normalised tags shape", ("SELECT * FROM tags WHERE taggable_type = ? AND taggable_id = ?", 250) in rep)
    _check("sorted by count then sql", rep[0][0] < rep[1][0])
