"""Security & Compliance at Scale - starter.

A fail-closed deployment guardrail plus a tiny STRIDE helper.
Plain Python 3.9+, no dependencies. Run: python3 starter.py
Fill in the three TODO functions until every self-check passes.
"""
from datetime import date

# Policy: each rule is (field, set_of_allowed_values, default_if_missing, message).
# A missing field takes the default, which is deliberately the INSECURE value,
# so a resource that forgets to set a field fails the check (fail closed).
POLICY = [
    ("publicNetworkAccess", {"Disabled"}, "Enabled",
     "public network access must be disabled"),
    ("minimumTlsVersion", {"TLS1_2", "TLS1_3"}, "TLS1_0",
     "minimum TLS version must be 1.2 or higher"),
    ("authMode", {"ManagedIdentity"}, "ConnectionString",
     "use managed identity, not long-lived secrets"),
    ("encryptionAtRest", {True}, False,
     "encryption at rest must be enabled"),
]


def check_resource(resource: dict) -> list:
    """Return a list of (resource_name, field, message) for every violated rule.

    - Use resource["name"] as resource_name.
    - Missing fields use the rule's default (fail closed).
    - Return violations in POLICY order.
    """
    # TODO: implement
    raise NotImplementedError


def apply_exceptions(violations: list, exceptions: list, today: date) -> list:
    """Remove violations covered by a valid exception.

    An exception is a dict: {"resource", "field", "owner", "expires": date}.
    It is valid only if it has a non-empty owner AND expires is strictly after today.
    Return the remaining violations, preserving order.
    """
    # TODO: implement
    raise NotImplementedError


# STRIDE-per-element (as used in Microsoft's threat modeling guidance):
#   external_entity -> S, R
#   process         -> S, T, R, I, D, E
#   data_store      -> T, R, I, D   (R matters most when the store holds audit logs)
#   data_flow       -> T, I, D
def stride_for(element_type: str) -> str:
    """Return the STRIDE letters to examine for an element type, in S-T-R-I-D-E order.

    Raise ValueError for an unknown element type.
    """
    # TODO: implement
    raise NotImplementedError


# ---------------------------------------------------------------- self-checks
def _self_check():
    good = {"name": "reports-store", "publicNetworkAccess": "Disabled",
            "minimumTlsVersion": "TLS1_2", "authMode": "ManagedIdentity",
            "encryptionAtRest": True}
    assert check_resource(good) == [], "a compliant resource has no violations"

    bare = {"name": "legacy-store"}
    v = check_resource(bare)
    assert len(v) == 4, "missing fields must fail closed (expected 4 violations)"
    assert v[0] == ("legacy-store", "publicNetworkAccess",
                    "public network access must be disabled")

    tls_only = dict(good, name="api", minimumTlsVersion="TLS1_1")
    assert [f for _, f, _ in check_resource(tls_only)] == ["minimumTlsVersion"]

    today = date(2026, 12, 5)
    exc = [
        {"resource": "legacy-store", "field": "authMode", "owner": "team-a",
         "expires": date(2027, 3, 31)},                     # valid
        {"resource": "legacy-store", "field": "publicNetworkAccess", "owner": "",
         "expires": date(2027, 3, 31)},                     # no owner -> ignored
        {"resource": "legacy-store", "field": "encryptionAtRest", "owner": "team-a",
         "expires": date(2026, 12, 5)},                     # expires today -> ignored
    ]
    remaining = [f for _, f, _ in apply_exceptions(v, exc, today)]
    assert remaining == ["publicNetworkAccess", "minimumTlsVersion", "encryptionAtRest"], remaining

    assert stride_for("external_entity") == "SR"
    assert stride_for("process") == "STRIDE"
    assert stride_for("data_store") == "TRID"
    assert stride_for("data_flow") == "TID"
    try:
        stride_for("cloud")
        raise AssertionError("unknown element types must raise ValueError")
    except ValueError:
        pass

    print("All self-checks passed.")


if __name__ == "__main__":
    _self_check()
