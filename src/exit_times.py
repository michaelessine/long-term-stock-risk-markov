"""
Computes exit-time statistics for high-risk regimes.

"""

import pandas as pd
from pathlib import Path
import numpy as np

STATE_DIR = Path("data/states")

if not STATE_DIR.exists():
    raise RuntimeError("data/states directory does not exist.")

state_files = list(STATE_DIR.glob("*_states.csv"))
if not state_files:
    raise RuntimeError("No state files found.")

results = []

for file in state_files:
    ticker = file.stem.replace("_states", "")
    df = pd.read_csv(file)

    # extract discrete state sequence
    states = df["state"].values

    exit_durations = []
    i = 0

    # scan state sequence to identify contiguous high-risk periods
    while i < len(states):
        if states[i] == 2:  # high risk entered
            start = i
            i += 1
            # continue until the regime exits high risk
            while i < len(states) and states[i] == 2:
                i += 1
            # duration of the high-risk episode
            duration = i - start
            exit_durations.append(duration)
        else:
            i += 1

    # summarize exit-time statistics for the stock
    if exit_durations:
        avg_exit = np.mean(exit_durations)
        max_exit = np.max(exit_durations)
    else:
        avg_exit = 0
        max_exit = 0

    results.append({
        "ticker": ticker,
        "avg_exit_days": round(avg_exit, 1),
        "max_exit_days": int(max_exit),
        "high_risk_episodes": len(exit_durations)
    })

# save exit-time metrics
result_df = pd.DataFrame(results)
result_df.to_csv("data/exit_times.csv", index=False)


print("\nHigh-risk exit time analysis:\n")
print(result_df.sort_values("avg_exit_days").reset_index(drop=True))
