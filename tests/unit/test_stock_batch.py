import pytest
from pydantic import ValidationError

from aredvi.schemas import StockBatch


def test_stock_batch_accepts_multiple_valid_stocks():
    batch = StockBatch(
        stocks=[
            {"symbol": "AAPL", "price": 250.50},
            {"symbol": "MSFT", "price": 450.00},
            {"symbol": "NVDA", "price": 140.00},
        ]
    )

    assert len(batch.stocks) == 3
    assert batch.stocks[0].symbol == "AAPL"
    assert batch.stocks[1].symbol == "MSFT"


def test_stock_batch_rejects_negative_price():
    with pytest.raises(ValidationError):
        StockBatch(
            stocks=[
                {"symbol": "AAPL", "price": 250.50},
                {"symbol": "MSFT", "price": -450.00},
            ]
        )


def test_stock_batch_rejects_empty_stocks():
    with pytest.raises(ValidationError):
        StockBatch(stocks=[])