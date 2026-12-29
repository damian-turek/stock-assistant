# stock-assistant

Collect historical stock prices and recent news data to support future next-day price prediction with machine learning.

## Requirements

- Python 3.14+

Project dependencies (including development tools `pytest` and `ruff`) are defined in `pyproject.toml`.

## Installation

Create and activate a virtual environment, then install dependencies from `pyproject.toml`:

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip install ".[dev]"
```

## Usage

Run the collector from the repository root:

```bash
.venv/bin/python -m src.main
```

For each symbol in `NVDA`, `AAPL`, `MSFT`, `GOOGL`, `AMZN`, `META`, `TSLA`, `BRK-B`, and `JPM`, `src/main.py` currently:

1. Fetches daily historical prices from Yahoo Finance (`2023-01-01` to `2024-01-01`, end date exclusive) via `src/collectors/prices.py` and saves them to `data/raw/prices/{SYMBOL}.csv`.
2. Fetches up to 10 recent news items from Yahoo Finance via `src/collectors/news.py` and saves them to `data/raw/news/{SYMBOL}.json`.
3. Fetches up to 10 recent news items from the Google News RSS feed via `src/collectors/google_news.py` and saves them to `data/raw/news/google_{SYMBOL}.json`.

Generated files under `data/` are ignored by Git and are written directly by symbol (re-running `src/main.py` overwrites existing files for those symbols).

## Additional Modules

- `src/collectors/financial_data.py` provides Financial Data API helpers (`fetch_financial_data_prices`, `fetch_financial_data_symbols`) using `fdnpy` and the `FINANCIALDATA_API_KEY` environment variable (loaded from `.env` if present). These helpers are not yet called from `src/main.py`.
- `src/collectors/storage.py` also provides `load_price_history`, which loads saved price CSV files with a UTC timezone-aware `Date` index.

## Development

Run the test suite:

```bash
.venv/bin/python -m pytest -v
```

Run the linter:

```bash
.venv/bin/ruff check src tests
```
