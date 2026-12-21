def normalize_symbol(symbol: str) -> str:
    """Normalize a stock symbol by trimming whitespace and uppercasing it."""
    return symbol.strip().upper()