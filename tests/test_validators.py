import pytest
from bot.validators import validate_inputs


def test_valid_market_order():

    side, order_type = validate_inputs(
        "BTCUSDT",
        "BUY",
        "MARKET",
        1,
        None,
        None
    )

    assert side == "BUY"
    assert order_type == "MARKET"


def test_invalid_side():

    with pytest.raises(ValueError):
        validate_inputs(
            "BTCUSDT",
            "INVALID",
            "MARKET",
            1,
            None,
            None
        )


def test_limit_requires_price():

    with pytest.raises(ValueError):
        validate_inputs(
            "BTCUSDT",
            "BUY",
            "LIMIT",
            1,
            None,
            None
        )


def test_stop_limit_requires_prices():

    with pytest.raises(ValueError):
        validate_inputs(
            "BTCUSDT",
            "BUY",
            "STOP_LIMIT",
            1,
            70000,
            None
        )
