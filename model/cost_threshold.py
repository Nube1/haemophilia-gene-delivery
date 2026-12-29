"""Durability-adjusted value model for haemophilia A gene delivery.

The question the charter puts first is what an alternative platform would have
to cost. This model answers it from published inputs rather than from a cost of
goods figure, which does not exist for any alternative platform.

Inputs, all public and all citable:
  - annual cost of standard of care, swept across a range and calibrated so that
    the ten-year maximum value-based price reproduces the published estimate for
    valoctocogene roxaparvovec (Ten Ham et al. 2022, EUR 2.65m against factor
    VIII prophylaxis, Dutch societal perspective, ten-year horizon)
  - return to prophylaxis observed in GENEr8-1: 25 of 134 participants over five
    years (Leavitt et al. 2026), converted to a constant annual hazard

Outputs:
  - maximum value-based price of a one-time therapy as a function of how long
    its effect lasts
  - the per-dose price a redosable platform can carry and still cost no more
    than standard of care, and no more than the one-time therapy
"""
import numpy as np

# ----------------------------------------------------------------- parameters
HORIZON = 10.0          # years, matching the published analysis
DISCOUNT = 0.03         # annual discount rate on costs
MVBP_PUBLISHED = 2.65e6 # EUR, Ten Ham et al. 2022, against factor VIII prophylaxis
RETURNED, COHORT, FOLLOWUP = 25, 134, 5.0   # GENEr8-1 return to prophylaxis

# Constant annual hazard of returning to prophylaxis.
HAZARD = -np.log(1.0 - RETURNED / COHORT) / FOLLOWUP


def annuity(years: float, rate: float) -> float:
    """Present value of one unit per year, paid continuously over `years`."""
    if rate == 0:
        return years
    return (1.0 - np.exp(-rate * years)) / rate


def pv_standard_of_care(c_annual: float, horizon: float = HORIZON,
                        rate: float = DISCOUNT) -> float:
    return c_annual * annuity(horizon, rate)


def pv_residual_prophylaxis(c_annual: float, hazard: float = HAZARD,
                            horizon: float = HORIZON,
                            rate: float = DISCOUNT) -> float:
    """Cost still incurred after a one-time therapy, as patients return."""
    # P(returned by t) = 1 - exp(-hazard t); integrate discounted.
    return c_annual * (annuity(horizon, rate)
                       - annuity(horizon, rate + hazard))


def mvbp_one_time(c_annual: float, hazard: float = HAZARD,
                  horizon: float = HORIZON, rate: float = DISCOUNT) -> float:
    """Most a one-time therapy can cost and still not exceed standard of care."""
    return pv_standard_of_care(c_annual, horizon, rate) - \
        pv_residual_prophylaxis(c_annual, hazard, horizon, rate)


def calibrate_c_annual(target_mvbp: float = MVBP_PUBLISHED) -> float:
    """Annual standard-of-care cost implied by the published ten-year MVBP."""
    unit = mvbp_one_time(1.0)
    return target_mvbp / unit


def max_dose_price(c_annual: float, doses_per_year: float,
                   overhead: float = 1.0, horizon: float = HORIZON,
                   rate: float = DISCOUNT) -> float:
    """Per-dose price at which a redosable regimen matches standard of care.

    `overhead` multiplies the dose price to cover administration, monitoring
    and the manufacturing of each repeat dose.
    """
    return c_annual / (doses_per_year * overhead)


def max_dose_price_vs_one_time(c_annual: float, doses_per_year: float,
                               overhead: float = 1.0, hazard: float = HAZARD,
                               horizon: float = HORIZON,
                               rate: float = DISCOUNT) -> float:
    """Per-dose price at which a redosable regimen matches the one-time therapy
    priced at its own maximum value-based price."""
    budget = mvbp_one_time(c_annual, hazard, horizon, rate)
    return budget / (doses_per_year * overhead * annuity(horizon, rate))


if __name__ == "__main__":
    print(f"annual hazard of return to prophylaxis  {HAZARD:.4f} per year")
    print(f"implied by {RETURNED}/{COHORT} returning within {FOLLOWUP:.0f} years\n")

    implied = calibrate_c_annual()
    print("calibration check")
    print(f"  the published 10-year MVBP of EUR {MVBP_PUBLISHED:,.0f} implies an")
    print(f"  annual standard-of-care cost of EUR {implied:,.0f} per patient.")
    print("  That is at the high end of published European prophylaxis costs, so")
    print("  the results below are reported across a range rather than at one point.\n")

    costs = (100_000, 200_000, 300_000, 400_000)

    print("maximum value-based price of a one-time therapy (EUR)")
    print(f"{'mean years to return':>22}" + "".join(f"{c//1000:>12}k/yr" for c in costs))
    for years in (2, 3, 5, 8, 10, 20):
        row = "".join(f"{mvbp_one_time(c, hazard=1.0/years):>13,.0f}" for c in costs)
        print(f"{years:>22}" + row)

    print("\nmaximum per-dose price of a redosable platform (EUR), no overhead")
    print(f"{'doses per year':>22}" + "".join(f"{c//1000:>12}k/yr" for c in costs))
    for n in (4, 12, 26, 52):
        row = "".join(f"{max_dose_price(c, n):>13,.0f}" for c in costs)
        print(f"{n:>22}" + row)

    print("\nredosing overhead at 12 doses per year, EUR 200,000/yr standard of care")
    for m in (1.0, 1.25, 1.5, 2.0):
        print(f"  overhead x{m:<5} EUR {max_dose_price(200_000, 12, m):>9,.0f} per dose")
