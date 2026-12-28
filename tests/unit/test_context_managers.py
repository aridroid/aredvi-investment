from aredvi.context_managers import StockResource
import pytest


def test_stock_resource_opens_and_closes(capsys):
    with StockResource():
        print("Processing stock")

    output = capsys.readouterr().out

    assert output == (
        "Opening stock resource\n"
        "Processing stock\n"
        "Closing stock resource\n"
    )



def test_stock_resource_closes_when_exception_occurs(capsys):
    with pytest.raises(ValueError, match="Invalid stock"):
        with StockResource():
            raise ValueError("Invalid stock")

    output = capsys.readouterr().out

    assert output == (
        "Opening stock resource\n"
        "Closing stock resource\n"
    )    