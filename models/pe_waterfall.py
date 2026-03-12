from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WaterfallResult:
    capital_returned: float
    preferred_return: float
    gp_catchup: float
    residual_split_lp: float
    residual_split_gp: float
    lp_distribution: float
    gp_distribution: float
    carry_paid: float
    total_distributions: float


def pe_waterfall(
    capital: float,
    fund_return: float,
    hurdle_rate: float,
    carry: float,
    catchup: float,
    hard_hurdle: bool = True,
) -> WaterfallResult:
    if capital <= 0:
        raise ValueError("capital must be positive.")
    if fund_return < 0:
        raise ValueError("fund_return must be non-negative.")
    if not 0 <= hurdle_rate <= 1:
        raise ValueError("hurdle_rate must be between 0 and 1.")
    if not 0 <= carry <= 1:
        raise ValueError("carry must be between 0 and 1.")
    if not 0 <= catchup <= 1:
        raise ValueError("catchup must be between 0 and 1.")

    total_proceeds = capital * (1 + fund_return)
    remaining = total_proceeds

    capital_returned = min(capital, remaining)
    remaining -= capital_returned

    preferred_return = 0.0
    if remaining > 0:
        required_pref = capital * hurdle_rate
        preferred_return = min(required_pref, remaining)
        remaining -= preferred_return

    gp_catchup = 0.0
    if remaining > 0 and catchup > 0 and carry > 0:
        catchup_target = (carry / max(1 - carry, 1e-9)) * preferred_return if hard_hurdle else carry * max(total_proceeds - capital, 0)
        gp_catchup = min(catchup_target * catchup, remaining)
        remaining -= gp_catchup

    residual_gp = remaining * carry if remaining > 0 else 0.0
    residual_lp = remaining - residual_gp if remaining > 0 else 0.0

    lp_distribution = capital_returned + preferred_return + residual_lp
    gp_distribution = gp_catchup + residual_gp

    return WaterfallResult(
        capital_returned=float(capital_returned),
        preferred_return=float(preferred_return),
        gp_catchup=float(gp_catchup),
        residual_split_lp=float(residual_lp),
        residual_split_gp=float(residual_gp),
        lp_distribution=float(lp_distribution),
        gp_distribution=float(gp_distribution),
        carry_paid=float(gp_distribution),
        total_distributions=float(lp_distribution + gp_distribution),
    )
