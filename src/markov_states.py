"""
Assigns discrete risk regimes to each stock based on rolling volatility.

"""

import pandas as pd
from pathlib import Path

FEATURE_DIR = Path("data/features")
STATE_DIR = Path("data/states")

if not FEATURE_DIR.exists():
    raise RuntimeError("data/features directory does not exist. Run features.py first.")

# collect feature files for all tickers
feature_files = list(FEATURE_DIR.glob("*_features.csv"))
if not feature_files:
    raise RuntimeError("No feature files found in data/features.")

# create output directory if needed
STATE_DIR.mkdir(parents=True, exist_ok=True)

# function that maps rolling volatility to a discrete risk regime
def risk_state(vol):
    if vol < 0.2:
        return 0  # low risk
    elif vol < 0.35:
        return 1  # medium risk
    else:
        return 2  # high risk

# assign risk regimes for each ticker independently
for file in feature_files:
    ticker = file.stem.replace("_features", "")
    print(f"Creating states for {ticker}")

    df = pd.read_csv(file)

    if "vol_60d" not in df.columns:
        raise RuntimeError(f"'vol_60d' missing in {file.name}")

    # apply regime classification based on volatility thresholds
    df["state"] = df["vol_60d"].apply(risk_state)

    # save only the discrete state sequence
    out_file = STATE_DIR / f"{ticker}_states.csv"
    df[["state"]].to_csv(out_file, index=False)

    print(f"Saved {out_file}")
