from pydantic import BaseModel, Field


class StockInput(BaseModel):
    symbol: str
    price: float = Field(ge=0, strict=True)


class StockBatch(BaseModel):
    stocks: list[StockInput] = Field(min_length=1)