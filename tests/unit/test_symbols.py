from aredvi.symbols import normalize_symbol


def test_normalize_symbol_converts_lowercase_to_uppercase():
    result = normalize_symbol("aapl")

    assert result == "AAPL"


def test_normalize_symbol_removes_surrounding_whitespace():
    result = normalize_symbol(" msft ")

    assert result == "MSFT"


def test_normalize_symbol_handles_mixed_case():
    result = normalize_symbol("GoOg")

    assert result == "GOOG"