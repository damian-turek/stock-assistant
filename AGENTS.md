## Project goal

Create app which collects stock data and tries to predict the stock price for the next day using machine learning
algorithms. The app will provide users with insights and recommendations based on historical data and trends.

## Commands

    - Start project: `.venv/bin/python -m src.main`
    - Tests: `.venv/bin/python -m pytest -v`
    - Lint: `.venv/bin/ruff check src tests`

## Convention

    - Python version: 3.14
    - Always use full imports from `src`, for example `from src.collector import StockCollector`
    - Create app which collects stock data and tries to predict the stock price for the next day using machine
    - Do not use `PYTHONPATH=src` in tests or scripts.
    - Do not perform side effects (loading `.env`, HTTP requests) when importing a module.
    - Add type hints and explicit imports (e.g., `import urllib.error`).
    - After making changes to the code, run `ruff check src tests` and `pytest`.

## Data Rules (for ML)

    - Store all timestamps in UTC (ISO 8601 for JSON, timezone-aware UTC for CSV/Parquet).
    - Do not permanently overwrite historical news items—prefer storing them with a timestamp or appending them with deduplication.
    - Each news source should ultimately map data to a common schema with `published_at_utc` and `collected_at_utc`.
    - Do not add files from `data/` to the repository.

## Tests

    - Unit tests must not perform actual network requests—mock API clients and `urlopen`.
    - Mocks should verify the key arguments passed to the API/URL.
    - Use `monkeypatch.setenv` / `monkeypatch.delenv` for environment variables in tests.
    - Test error paths and edge cases (empty responses, invalid XML, missing API key).

## Git and Communication

    - Respond in Polish; write code names and error messages in English.
    - Do not commit `.env`, `.DS_Store`, `__pycache__/`, `*.pyc`, or `data/`.
    - Submit pull requests to the team’s designated target branch (do not mix unrelated changes).