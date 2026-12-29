from pathlib import Path

from src.collectors.google_news import fetch_google_news
from src.collectors.news import fetch_news
from src.collectors.prices import fetch_price_history
from src.collectors.storage import store_data_in_file, store_news_in_file

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"


def main():
    stocks = [
        "NVDA",
        "AAPL",
        "MSFT",
        "GOOGL",
        "AMZN",
        "META",
        "TSLA",
        "BRK-B",
        "JPM",
    ]

    for stock in stocks:
        prices = fetch_price_history(stock, "2023-01-01", "2024-01-01")
        store_data_in_file(prices, str(DATA_DIR / "raw" / "prices" / f"{stock}.csv"))

        news = fetch_news(stock, 10)
        store_news_in_file(news, str(DATA_DIR / "raw" / "news" / f"{stock}.json"))

        google_news = fetch_google_news(stock, count=10)
        store_news_in_file(
            google_news, str(DATA_DIR / "raw" / "news" / f"google_{stock}.json")
        )


if __name__ == "__main__":
    main()
