import os

import pandas as pd
from dotenv import load_dotenv
from fdnpy import FinancialDataClient


load_dotenv()


def fetch_financial_data_prices(
    symbol: str,
    max_records: int = 300
) -> pd.DataFrame:

    api_key = os.getenv("FINANCIALDATA_API_KEY")

    if not api_key:
        raise RuntimeError(
            "FINANCIALDATA_API_KEY was not found. Check your .env file."
        )

    client = FinancialDataClient(api_key)

    records = client.get_stock_prices(
        identifier=symbol,
        max_records=max_records
    )

    if not records:
        raise ValueError(
            f"No price data found for {symbol}."
        )

    data = pd.DataFrame(records)

    data["date"] = pd.to_datetime(data["date"])

    data = data.rename(
        columns={
            "open": "Open",
            "high": "High",
            "low": "Low",
            "close": "Close",
            "volume": "Volume",
        }
    )

    data = data.set_index("date").sort_index()
    data.index.name = "Date"

    return data

def fetch_financial_data_symbols(
    max_records: int = 300
) -> pd.DataFrame:

    api_key = os.getenv("FINANCIALDATA_API_KEY")

    if not api_key:
        raise RuntimeError(
            "FINANCIALDATA_API_KEY was not found. Check your .env file."
        )

    client = FinancialDataClient(api_key)

    records = client.get_stock_symbols(
        max_records=max_records
    )

    if not records:
        raise ValueError(
            "No stock symbols found."
        )

    data = pd.DataFrame(records)

    return data
