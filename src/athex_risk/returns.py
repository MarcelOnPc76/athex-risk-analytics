"""Financial return calculations."""

import numpy as np
import pandas as pd


def simple_returns(prices: pd.Series) -> pd.Series:
    """Calculate consecutive simple returns from ordered positive prices."""
    if len(prices) < 2 or not prices.index.is_unique or not prices.index.is_monotonic_increasing:
        raise ValueError("Provide at least two uniquely indexed, ordered prices.")
    values = prices.astype(float)
    if not np.isfinite(values).all() or (values <= 0).any():
        raise ValueError("Prices must be finite and strictly positive.")
    return values.pct_change(fill_method=None).iloc[1:]
