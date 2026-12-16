from datetime import date
from pydantic import BaseModel, Field


class Asset(BaseModel):
    """
    Represents a financial asset that INTERIS can analyze.
    """

    ticker: str = Field(..., min_length=1)
    name: str | None = None
    exchange: str | None = None
    asset_type: str = "equity"

    start_date: date | None = None
    end_date: date | None = None

    currency: str = "INR"

    def __str__(self) -> str:
        if self.exchange:
            return f"{self.ticker} ({self.exchange})"
        return self.ticker