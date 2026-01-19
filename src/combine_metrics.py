import pandas as pd
from pathlib import Path

# load previous outputs 
stationary = pd.read_csv("data/stationary_distributions.csv")
exit_times = pd.read_csv("data/exit_times.csv")

# merge on ticker
df = pd.merge(stationary, exit_times, on="ticker")

# min-max normalization 
def normalize(series):
    return (series - series.min()) / (series.max() - series.min())

df["high_risk_norm"] = normalize(df["high_risk"])
df["exit_norm"] = normalize(df["avg_exit_days"])
df["episodes_norm"] = normalize(df["high_risk_episodes"])

# composite risk score 
df["risk_score"] = (
    0.5 * df["high_risk_norm"]
  + 0.3 * df["exit_norm"]
  + 0.2 * df["episodes_norm"]
)

# final ranking 
ranked = df.sort_values("risk_score")

print("\nComposite long-term risk ranking (lower is better):\n")
print(ranked[
    [
        "ticker",
        "risk_score",
        "high_risk",
        "avg_exit_days",
        "high_risk_episodes"
    ]
].reset_index(drop=True))

# save outputs
ranked[["ticker", "risk_score"]].to_csv("data/risk_scores.csv", index=False)