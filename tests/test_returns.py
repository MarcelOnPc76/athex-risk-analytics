import pandas as pd
import pytest

from athex_risk.returns import simple_returns


def test_simple_returns():
    # Synthetic prices used only as a unit test fixture.
    result = simple_returns(pd.Series([100.0, 110.0, 99.0]))
    assert result.tolist() == pytest.approx([0.1, -0.1])


@pytest.mark.parametrize("prices", [[100, 0], [100, float("nan")], [100]])
def test_invalid_prices(prices):
    with pytest.raises(ValueError):
        simple_returns(pd.Series(prices))
