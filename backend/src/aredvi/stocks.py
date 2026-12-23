from typing import Protocol
class Stock:
    def __init__(self, symbol: str, price: float) -> None:
        if price < 0:
            raise ValueError("Stock price cannot be negative")

        self.symbol = symbol
        self.price = price
class PriceProvider(Protocol):
    def get_price(self, symbol: str) -> float:
        ...       
class StockPriceService:
     def __init__(self, provider:PriceProvider) -> None:
        self.provider = provider    
     def get_stock(self, symbol: str) -> Stock:
        price = self.provider.get_price(symbol)
        return Stock(symbol=symbol, price=price)   