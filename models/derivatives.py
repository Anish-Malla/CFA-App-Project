from __future__ import annotations

from dataclasses import dataclass
from math import exp, log, sqrt
from typing import Iterable

import numpy as np
from scipy.stats import norm


@dataclass(frozen=True)
class OptionPayoffProfile:
    underlying_prices: np.ndarray
    payoffs: np.ndarray


@dataclass(frozen=True)
class OptionGreeks:
    delta: float
    gamma: float
    vega: float
    theta: float
    rho: float


def forward_price(spot_price: float, risk_free_rate: float, time_to_maturity: float, income_yield: float = 0.0) -> float:
    return float(spot_price * exp((risk_free_rate - income_yield) * time_to_maturity))


def black_scholes_price(
    spot_price: float,
    strike_price: float,
    risk_free_rate: float,
    volatility: float,
    time_to_maturity: float,
    option_type: str = "call",
) -> float:
    if spot_price <= 0 or strike_price <= 0:
        raise ValueError("spot_price and strike_price must be positive.")
    if volatility <= 0 or time_to_maturity <= 0:
        raise ValueError("volatility and time_to_maturity must be positive.")

    d1 = (
        log(spot_price / strike_price) + (risk_free_rate + 0.5 * volatility**2) * time_to_maturity
    ) / (volatility * sqrt(time_to_maturity))
    d2 = d1 - volatility * sqrt(time_to_maturity)

    if option_type == "call":
        return float(spot_price * norm.cdf(d1) - strike_price * exp(-risk_free_rate * time_to_maturity) * norm.cdf(d2))
    if option_type == "put":
        return float(strike_price * exp(-risk_free_rate * time_to_maturity) * norm.cdf(-d2) - spot_price * norm.cdf(-d1))
    raise ValueError("option_type must be 'call' or 'put'.")


def option_payoff(
    underlying_prices: Iterable[float],
    strike_price: float,
    premium: float = 0.0,
    option_type: str = "call",
    position: str = "long",
) -> OptionPayoffProfile:
    prices = np.asarray(list(underlying_prices), dtype=float)
    if option_type == "call":
        intrinsic_value = np.maximum(prices - strike_price, 0.0)
    elif option_type == "put":
        intrinsic_value = np.maximum(strike_price - prices, 0.0)
    else:
        raise ValueError("option_type must be 'call' or 'put'.")

    payoff = intrinsic_value - premium
    if position == "short":
        payoff = -payoff
    elif position != "long":
        raise ValueError("position must be 'long' or 'short'.")

    return OptionPayoffProfile(underlying_prices=prices, payoffs=payoff)


def black_scholes_greeks(
    spot_price: float,
    strike_price: float,
    risk_free_rate: float,
    volatility: float,
    time_to_maturity: float,
    option_type: str = "call",
) -> OptionGreeks:
    if spot_price <= 0 or strike_price <= 0:
        raise ValueError("spot_price and strike_price must be positive.")
    if volatility <= 0 or time_to_maturity <= 0:
        raise ValueError("volatility and time_to_maturity must be positive.")

    d1 = (
        log(spot_price / strike_price) + (risk_free_rate + 0.5 * volatility**2) * time_to_maturity
    ) / (volatility * sqrt(time_to_maturity))
    d2 = d1 - volatility * sqrt(time_to_maturity)
    pdf = norm.pdf(d1)

    if option_type == "call":
        delta = norm.cdf(d1)
        theta = (-(spot_price * pdf * volatility) / (2 * sqrt(time_to_maturity))) - (
            risk_free_rate * strike_price * exp(-risk_free_rate * time_to_maturity) * norm.cdf(d2)
        )
        rho = strike_price * time_to_maturity * exp(-risk_free_rate * time_to_maturity) * norm.cdf(d2)
    elif option_type == "put":
        delta = norm.cdf(d1) - 1
        theta = (-(spot_price * pdf * volatility) / (2 * sqrt(time_to_maturity))) + (
            risk_free_rate * strike_price * exp(-risk_free_rate * time_to_maturity) * norm.cdf(-d2)
        )
        rho = -strike_price * time_to_maturity * exp(-risk_free_rate * time_to_maturity) * norm.cdf(-d2)
    else:
        raise ValueError("option_type must be 'call' or 'put'.")

    gamma = pdf / (spot_price * volatility * sqrt(time_to_maturity))
    vega = spot_price * pdf * sqrt(time_to_maturity)
    return OptionGreeks(delta=float(delta), gamma=float(gamma), vega=float(vega), theta=float(theta), rho=float(rho))
