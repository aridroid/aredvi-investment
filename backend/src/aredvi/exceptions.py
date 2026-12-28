class StockNotFoundError(Exception):
    code = "STOCK_NOT_FOUND"

    def __init__(self, symbol: str) -> None:
        self.symbol = symbol
        super().__init__(f"Stock {symbol} was not found")