import pytest
from pydantic import ValidationError

from aredvi.schemas import StockInput


def test_stock_input_accepts_valid_data():
    stock = StockInput(
        symbol="AAPL",
        price=250.50
    )

    assert stock.symbol == "AAPL"
    assert stock.price == 250.50


def test_stock_input_rejects_negative_price():
    with pytest.raises(ValidationError):
        StockInput(
            symbol="AAPL",
            price=-50.0
        )


def test_stock_input_rejects_missing_symbol():
    with pytest.raises(ValidationError):
        StockInput(price=250.50)


def test_stock_input_rejects_invalid_price_type():
    with pytest.raises(ValidationError):
        StockInput(
            symbol="AAPL",
            price="not-a-number"
        )


def test_stock_input_rejects_boolean_price():
    with pytest.raises(ValidationError):
        StockInput(
            symbol="AAPL",
            price=True
        )


def test_stock_input_accepts_integer_price():
    stock = StockInput(
        symbol="AAPL",
        price=250
    )

    assert stock.price == 250.0
    assert isinstance(stock.price, float)