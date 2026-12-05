"""Unit-cost and efficiency helpers for the image-processing API plan.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""


def cost_per_thousand(monthly_costs: dict, monthly_requests: int) -> float:
    """Return total monthly cost per 1,000 requests.

    monthly_costs maps category -> dollars, e.g. {"compute": 42000, ...}.
    Raise ValueError if monthly_requests <= 0.
    """
    # TODO: implement
    raise NotImplementedError


def cheaper_option(hours_used: float, on_demand_rate: float, committed_rate: float,
                   hours_in_month: float = 730) -> str:
    """Compare paying on-demand only for hours used versus paying the committed
    rate for every hour in the month.

    on-demand cost  = hours_used * on_demand_rate
    committed cost  = hours_in_month * committed_rate
    Return "committed" if committed cost is strictly lower, else "on_demand".
    """
    # TODO: implement
    raise NotImplementedError


def rank_efficiency_projects(projects: list, engineer_week_cost: float,
                             max_payback_months: float) -> list:
    """projects: list of dicts with 'name', 'monthly_savings', 'engineer_weeks'.

    payback_months = engineer_weeks * engineer_week_cost / monthly_savings
    Skip projects with monthly_savings <= 0 or payback_months > max_payback_months.
    Return project names sorted by payback_months ascending
    (ties: larger monthly_savings first).
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    costs = {"compute": 42_000, "storage": 9_000, "data_transfer": 6_000, "logging": 3_000}
    c = cost_per_thousand(costs, 300_000_000)
    _check("cost per 1,000 = $0.20", abs(c - 0.20) < 1e-9)

    try:
        cost_per_thousand(costs, 0)
        _check("raises on zero requests", False)
    except ValueError:
        _check("raises on zero requests", True)

    # breakeven = 0.06 / 0.10 = 60% of 730 h = 438 h
    _check("500 h used -> committed", cheaper_option(500, 0.10, 0.06) == "committed")
    _check("300 h used -> on_demand", cheaper_option(300, 0.10, 0.06) == "on_demand")

    projects = [
        {"name": "autoscale-fleet", "monthly_savings": 10_000, "engineer_weeks": 8},   # 4.0 mo
        {"name": "storage-lifecycle", "monthly_savings": 2_000, "engineer_weeks": 2},  # 5.0 mo
        {"name": "zone-aware-routing", "monthly_savings": 30_000, "engineer_weeks": 36},  # 6.0 mo
        {"name": "rewrite-service", "monthly_savings": 1_000, "engineer_weeks": 40},   # 200 mo
        {"name": "no-op", "monthly_savings": 0, "engineer_weeks": 1},
    ]
    ranked = rank_efficiency_projects(projects, engineer_week_cost=5_000, max_payback_months=12)
    _check("ranked by payback, long payback skipped",
           ranked == ["autoscale-fleet", "storage-lifecycle", "zone-aware-routing"])
