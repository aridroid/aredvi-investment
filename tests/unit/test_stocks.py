import pytest

from aredvi.stocks import Stock
from aredvi.stocks import Stock, StockPriceService

def test_stock_rejects_negative_price():
    with pytest.raises(ValueError):
        Stock(symbol="MSFT", price=-450)
        
def test_stock_accepts_valid_price():
    stock = Stock(symbol="MSFT", price=450)
    assert stock.symbol == "MSFT"
    assert stock.price == 450   
    
class FakePriceProvider:
     def __init__(self):
        self.requested_symbol = None

     def get_price(self, symbol: str) -> float:
        self.requested_symbol = symbol
        return 450.0
    
def test_stock_price_service_uses_provider():
    provider = FakePriceProvider()
    service = StockPriceService(provider)

    stock = service.get_stock("MSFT")

    assert stock.symbol == "MSFT"
    assert stock.price == 450.0
    assert provider.requested_symbol == "MSFT"      