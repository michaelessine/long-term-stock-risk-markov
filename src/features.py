"""
Computes long-term risk features for each stock using historical daily price data.

"""

import pandas as pd
import numpy as np
from pathlib import Path

PRICE_DIR = Path("data/prices")
FEATURE_DIR = Path("data/features")

FEATURE_DIR.mkdir(parents=True, exist_ok=True)

COLUMNS = ["Date", "Close", "High", "Low", "Open", "Volume"]

for file in PRICE_DIR.glob("*.csv"):
    ticker = file.stem
    print(f"Processing {ticker}...")

    # Read raw CSV; select wanted columns
    df = pd.read_csv(
        file,
        sep=",",
        skiprows=3,          
        names=COLUMNS,       
        parse_dates=["Date"]
    )

    df = df.set_index("Date")

    # Force numeric columns
    for col in ["Open", "High", "Low", "Close", "Volume"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop rows with missing closing prices
    df = df.dropna(subset=["Close"])

    # Risk features
    df["return"] = df["Close"].pct_change(fill_method=None)
    df["vol_60d"] = df["return"].rolling(60).std() * np.sqrt(252)
    df["drawdown"] = df["Close"] / df["Close"].cummax() - 1

     # Keep only feature columns
    features = df[["return", "vol_60d", "drawdown"]].dropna()

    features.to_csv(FEATURE_DIR / f"{ticker}_features.csv")
