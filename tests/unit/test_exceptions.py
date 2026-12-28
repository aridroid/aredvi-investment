import pytest

from aredvi.exceptions import StockNotFoundError
@pytest.fixture
def stock_not_found_error():
    return StockNotFoundError("AAPL")


def test_stock_not_found_error_can_be_raised():
    with pytest.raises(StockNotFoundError):
        raise StockNotFoundError("AAPL")
    
def test_stock_not_found_error_preserves_message(stock_not_found_error):
    assert str(stock_not_found_error) == "Stock AAPL was not found"
      
def test_stock_not_found_error_has_structured_attributes(stock_not_found_error):
    assert stock_not_found_error.code == "STOCK_NOT_FOUND"
    assert stock_not_found_error.symbol == "AAPL"
    assert str(stock_not_found_error) == "Stock AAPL was not found"    
    