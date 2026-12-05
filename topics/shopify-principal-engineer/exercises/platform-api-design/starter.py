"""API change-review helpers for a versioned public GraphQL API.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""

# Change kinds you will see. Decide which are breaking for existing clients.
CHANGE_KINDS = {
    "add_type",
    "add_nullable_output_field",
    "add_optional_argument",
    "add_enum_value",                # assume the API documents that clients must tolerate new enum values
    "remove_field",
    "rename_field",
    "change_field_type",
    "output_non_null_to_nullable",
    "output_nullable_to_non_null",
    "add_required_argument",
    "semantic_change",               # same schema, different meaning or format
}


def is_breaking(kind: str) -> bool:
    """Return True if this kind of change breaks existing clients.

    Breaking: remove_field, rename_field, change_field_type,
              output_non_null_to_nullable, add_required_argument, semantic_change
    Everything else in CHANGE_KINDS is non-breaking.
    Raise ValueError for a kind not in CHANGE_KINDS.
    """
    # TODO: implement
    raise NotImplementedError


def end_of_support(version: str, support_months: int = 12) -> str:
    """version is 'YYYY-MM' (release month). Return the 'YYYY-MM' month in which
    support ends: release month + support_months, handling year boundaries.

    end_of_support('2025-04') -> '2026-04'
    end_of_support('2025-10', 15) -> '2027-01'
    """
    # TODO: implement
    raise NotImplementedError


def apps_to_contact(usage: dict, deprecated_fields: set, min_calls: int = 1) -> list:
    """usage maps app name -> {field name: calls in last 30 days}.

    Return the names of apps whose TOTAL calls to deprecated fields is >= min_calls,
    sorted by that total descending, then by app name ascending for ties.
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    _check("adding nullable output is safe", is_breaking("add_nullable_output_field") is False)
    _check("rename is breaking", is_breaking("rename_field") is True)
    _check("required arg is breaking", is_breaking("add_required_argument") is True)
    _check("optional arg is safe", is_breaking("add_optional_argument") is False)
    _check("non-null -> nullable output is breaking", is_breaking("output_non_null_to_nullable") is True)
    _check("semantic change is breaking", is_breaking("semantic_change") is True)
    try:
        is_breaking("make_it_faster")
        _check("unknown kind raises", False)
    except ValueError:
        _check("unknown kind raises", True)

    _check("2025-04 -> 2026-04", end_of_support("2025-04") == "2026-04")
    _check("2025-10 +15 -> 2027-01", end_of_support("2025-10", 15) == "2027-01")
    _check("2026-01 +9 -> 2026-10", end_of_support("2026-01", 9) == "2026-10")

    usage = {
        "loyalty-app": {"Customer.acceptsMarketing": 120_000, "Order.name": 5_000},
        "email-app": {"Customer.acceptsMarketing": 900_000},
        "report-app": {"Order.name": 40_000},
        "crm-app": {"Customer.acceptsMarketing": 120_000},
        "tiny-app": {"Customer.acceptsMarketing": 3},
    }
    deprecated = {"Customer.acceptsMarketing"}
    _check(
        "contact list ordered by usage, ties by name",
        apps_to_contact(usage, deprecated) == ["email-app", "crm-app", "loyalty-app", "tiny-app"],
    )
    _check(
        "min_calls filters light users",
        apps_to_contact(usage, deprecated, min_calls=1_000) == ["email-app", "crm-app", "loyalty-app"],
    )
