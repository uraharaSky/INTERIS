from datetime import date

import pandas as pd
import yfinance as yf


class MarketData:
    """
    Market data provider for INTERIS.

    Responsible for downloading and normalizing
    historical market data.
    """

    def get_prices(
        self,
        ticker: str,
        start: date | str,
        end: date | str,
    ) -> pd.DataFrame:
        """
        Fetch historical price data for a single asset.

        Parameters
        ----------
        ticker:
            Market ticker, e.g. "TCS.NS".

        start:
            Start date of the requested period.

        end:
            End date of the requested period.

        Returns
        -------
        pd.DataFrame
            Historical OHLCV data indexed by date.
        """

        data = yf.download(
            ticker,
            start=start,
            end=end,
            auto_adjust=True,
            progress=False,
        )

        if data.empty:
            raise ValueError(
                f"No market data found for ticker: {ticker}"
            )

        # yfinance can return a MultiIndex even for a single ticker.
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        data.index = pd.to_datetime(data.index)

        return data.sort_index()