import pandas as pd
import pytest

from src.collectors.financial_data import (
    fetch_financial_data_prices,
    fetch_financial_data_symbols,
)


def test_fetch_financial_data_prices(monkeypatch):
    records = [
        {
            "date": "2026-12-10",
            "trading_symbol": "NVDA",
            "open": 130.0,
            "high": 135.0,
            "low": 128.0,
            "close": 133.0,
            "volume": 100000,
        },
        {
            "date": "2026-12-09",
            "trading_symbol": "NVDA",
            "open": 125.0,
            "high": 132.0,
            "low": 124.0,
            "close": 130.0,
            "volume": 90000,
        },
    ]

    class FakeClient:
        def __init__(self, api_key):
            pass

        def get_stock_prices(self, identifier, max_records):
            return records

    monkeypatch.setattr(
        "src.collectors.financial_data.FinancialDataClient",
        FakeClient
    )
    monkeypatch.setattr(
        "src.collectors.financial_data.os.getenv",
        lambda name: "test-api-key"
    )

    data = fetch_financial_data_prices("NVDA", max_records=2)

    assert isinstance(data, pd.DataFrame)
    assert list(data.index.strftime("%Y-%m-%d")) == [
        "2026-12-09",
        "2026-12-10",
    ]
    assert "Open" in data.columns
    assert "High" in data.columns
    assert "Low" in data.columns
    assert "Close" in data.columns
    assert "Volume" in data.columns


def test_fetch_financial_data_prices_empty_response(monkeypatch):
    class FakeClient:
        def __init__(self, api_key):
            pass

        def get_stock_prices(self, identifier, max_records):
            return []

    monkeypatch.setattr(
        "src.collectors.financial_data.FinancialDataClient",
        FakeClient
    )
    monkeypatch.setattr(
        "src.collectors.financial_data.os.getenv",
        lambda name: "test-api-key"
    )

    with pytest.raises(ValueError, match="No price data found"):
        fetch_financial_data_prices("NVDA")


def test_fetch_financial_data_prices_missing_api_key(monkeypatch):
    monkeypatch.setattr(
        "src.collectors.financial_data.os.getenv",
        lambda name: None
    )

    with pytest.raises(RuntimeError, match="FINANCIALDATA_API_KEY"):
        fetch_financial_data_prices("NVDA")

def test_fetch_financial_data_symbols(monkeypatch):
    records = [
        {
            "trading_symbol": "NVDA",
            "registrant_name": "NVIDIA Corporation",
        },
        {
            "trading_symbol": "AAPL",
            "registrant_name": "Apple Inc.",
        },
    ]

    class FakeClient:
        def __init__(self, api_key):
            pass

        def get_stock_symbols(self, max_records):
            return records

    monkeypatch.setattr(
        "src.collectors.financial_data.FinancialDataClient",
        FakeClient
    )
    monkeypatch.setattr(
        "src.collectors.financial_data.os.getenv",
        lambda name: "test-api-key"
    )

    data = fetch_financial_data_symbols(max_records=2)

    assert isinstance(data, pd.DataFrame)
    assert len(data) == 2
    assert data["trading_symbol"].tolist() == ["NVDA", "AAPL"]
    assert data["registrant_name"].tolist() == [
        "NVIDIA Corporation",
        "Apple Inc.",
    ]


def test_fetch_financial_data_symbols_empty_response(monkeypatch):
    class FakeClient:
        def __init__(self, api_key):
            pass

        def get_stock_symbols(self, max_records):
            return []

    monkeypatch.setattr(
        "src.collectors.financial_data.FinancialDataClient",
        FakeClient
    )
    monkeypatch.setattr(
        "src.collectors.financial_data.os.getenv",
        lambda name: "test-api-key"
    )

    with pytest.raises(ValueError, match="No stock symbols found"):
        fetch_financial_data_symbols()

