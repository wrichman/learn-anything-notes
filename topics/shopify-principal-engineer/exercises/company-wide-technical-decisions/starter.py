"""Build-vs-buy TCO and door-type helpers for the transactional email decision.

Run: python3 starter.py   (no dependencies)
Fill in the TODOs until every self-check prints OK.
"""


def tco_build(initial_dev_years: float, maintain_dev_years_per_year: float,
              infra_per_year: float, dev_cost_per_year: float, years: int) -> float:
    """Return total cost of building over `years`.

    initial cost   = initial_dev_years * dev_cost_per_year   (paid once, in year 1)
    ongoing cost   = (maintain_dev_years_per_year * dev_cost_per_year + infra_per_year) per year,
                     for every year AFTER year 1 (year 1 is spent building; assume infra_per_year
                     is also paid in year 1).
    So: initial + infra_per_year + (years - 1) * (maintain * dev_cost + infra_per_year)
    """
    # TODO: implement
    raise NotImplementedError


def tco_buy(base_messages_per_year: float, price_per_thousand: float, growth: float,
            integrate_dev_years: float, maintain_dev_years_per_year: float,
            dev_cost_per_year: float, years: int) -> float:
    """Return total cost of buying over `years`.

    usage in year n (1-based) = base * (1 + growth) ** (n - 1) / 1000 * price_per_thousand
    integration = integrate_dev_years * dev_cost_per_year   (once)
    maintenance = maintain_dev_years_per_year * dev_cost_per_year every year
    """
    # TODO: implement
    raise NotImplementedError


def cheaper_option(build: float, buy: float, tolerance: float = 0.10) -> str:
    """Return 'build', 'buy', or 'tie'.

    'tie' when the two differ by no more than `tolerance` as a fraction of the larger value.
    A tie means cost should not decide; weigh differentiation, risk and reversibility instead.
    """
    # TODO: implement
    raise NotImplementedError


def classify_door(merchant_or_app_facing: bool, behind_internal_interface: bool,
                  stores_customer_data: bool) -> str:
    """Return 'one-way' or 'two-way'.

    Rules:
      - Anything merchants or apps must integrate with is 'one-way'.
      - Otherwise, a choice behind an internal interface is 'two-way'.
      - Otherwise, a choice that stores customer data is 'one-way'.
      - Everything else is 'two-way'.
    """
    # TODO: implement
    raise NotImplementedError


def _check(name, cond):
    print(("OK   " if cond else "FAIL ") + name)


if __name__ == "__main__":
    b = tco_build(initial_dev_years=3.75, maintain_dev_years_per_year=2,
                  infra_per_year=100_000, dev_cost_per_year=200_000, years=3)
    # 750k + 100k + 2 * (400k + 100k) = 1,850,000
    _check("tco_build = 1,850,000", abs(b - 1_850_000) < 1)

    u = tco_buy(base_messages_per_year=1_000_000_000, price_per_thousand=0.5, growth=0.4,
                integrate_dev_years=0.5, maintain_dev_years_per_year=0.5,
                dev_cost_per_year=200_000, years=3)
    # usage 500k + 700k + 980k = 2,180,000; integration 100k; maintenance 300k -> 2,580,000
    _check("tco_buy = 2,580,000", abs(u - 2_580_000) < 1)

    _check("build cheaper", cheaper_option(b, u) == "build")
    _check("tie within 10%", cheaper_option(1_000_000, 1_050_000) == "tie")
    _check("buy cheaper", cheaper_option(2_000_000, 1_000_000) == "buy")

    _check("template format for apps is one-way",
           classify_door(True, False, False) == "one-way")
    _check("provider behind Mailer is two-way",
           classify_door(False, True, True) == "two-way")
    _check("new primary datastore is one-way",
           classify_door(False, False, True) == "one-way")
    _check("team-local lint tool is two-way",
           classify_door(False, False, False) == "two-way")
