import os
from pathlib import Path

import pandas as pd
from fdnpy import FinancialDataClient


def _load_env_file() -> None:
    env_path = Path(__file__).resolve().parents[2] / ".env"

    if not env_path.exists():
        return

    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()

        if not line or line.startswith("#") or "=" not in line:
            continue

        name, value = line.split("=", 1)
        name = name.strip()
        value = value.strip().strip("\"'")

        if name:
            os.environ.setdefault(name, value)


_load_env_file()


def _get_api_client() -> FinancialDataClient:
    api_key = os.getenv("FINANCIALDATA_API_KEY")

    if not api_key:
        raise RuntimeError(
            "FINANCIALDATA_API_KEY was not found. Check your .env file."
        )

    return FinancialDataClient(api_key)


def fetch_financial_data_prices(
    symbol: str,
    max_records: int = 300
) -> pd.DataFrame:

    client = _get_api_client()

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

    client = _get_api_client()

    records = client.get_stock_symbols(
        max_records=max_records
    )

    if not records:
        raise ValueError(
            "No stock symbols found."
        )

    return pd.DataFrame(records)
