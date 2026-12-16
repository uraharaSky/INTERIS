import numpy as np
import pandas as pd


def simple_returns(prices: pd.Series) -> pd.Series:
    """
    Calculate simple percentage returns from a price series.
    """

    if prices.empty:
        raise ValueError("Price series cannot be empty.")

    if (prices <= 0).any():
        raise ValueError("Prices must be positive.")

    returns = prices.pct_change()

    return returns.dropna()


def log_returns(prices: pd.Series) -> pd.Series:
    """
    Calculate logarithmic returns from a price series.
    """

    if prices.empty:
        raise ValueError("Price series cannot be empty.")

    if (prices <= 0).any():
        raise ValueError("Prices must be positive.")

    returns = np.log(prices / prices.shift(1))

    return returns.dropna()