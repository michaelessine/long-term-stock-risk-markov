"""
Downloads historical daily stock price data for a list of tickers
and saves each ticker as a separate CSV file.

Input:
- data/tickers.csv (list of tickers and sectors)
"""

import pandas as pd
import yfinance as yf
from pathlib import Path

# defining path
DATA_DIR = Path("data/prices")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# load list of tickers
tickers = pd.read_csv(
    "data/tickers.csv",
    encoding="utf-8",
    engine="python"
)

# download and store price data for each ticker independently
for ticker in tickers["ticker"]:
    print(f"Downloading {ticker}...")
    df = yf.download(ticker, start="2010-01-01", auto_adjust=True)

    # skip if no data
    if df.empty:
        print(f"  No data for {ticker}")
        continue

    df.to_csv(DATA_DIR / f"{ticker}.csv")
