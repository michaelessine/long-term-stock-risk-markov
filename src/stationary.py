"""
Computes long-run risk regime probabilities for each stock using a Markov chain.

"""

import numpy as np
import pandas as pd
from pathlib import Path

STATE_DIR = Path("data/states")

if not STATE_DIR.exists():
    raise RuntimeError("data/states directory does not exist. Run markov_states.py first.")

state_files = list(STATE_DIR.glob("*_states.csv"))
if not state_files:
    raise RuntimeError("No state files found in data/states.")

# Markov helpers
def transition_matrix(states, n_states=3):
    matrix = np.zeros((n_states, n_states))

    # count observed transitions between consecutive states
    for i in range(len(states) - 1):
        matrix[states[i], states[i + 1]] += 1

    # normalize rows to obtain transition probabilities
    row_sums = matrix.sum(axis=1)
    matrix = np.divide(
        matrix,
        row_sums[:, None],
        where=row_sums[:, None] != 0
    )

    return matrix

# stationary distribution computed via eigenvector to avoid slow convergence
# in near-absorbing Markov chains

def stationary_distribution(P):
    # solve for left eigenvector of P with eigenvalue 1
    evals, evecs = np.linalg.eig(P.T)
    idx = np.argmin(np.abs(evals - 1.0))
    pi = np.real(evecs[:, idx])
    # normalize and remove small numerical artifacts
    pi = pi / pi.sum()
    pi = np.clip(pi, 0, None)   
    pi = pi / pi.sum()
    return pi


# main processing
results = []

for file in state_files:
    ticker = file.stem.replace("_states", "")
    df = pd.read_csv(file)

    if "state" not in df.columns or len(df) < 20:
        print(f"Skipping {ticker}: invalid or insufficient data")
        continue

    states = df["state"].astype(int).values

    # estimate transition dynamics and long-run regime probabilities
    P = transition_matrix(states)
    pi = stationary_distribution(P)

    results.append({
        "ticker": ticker,
        "low_risk": pi[0],
        "medium_risk": pi[1],
        "high_risk": pi[2]
    })

if not results:
    raise RuntimeError("No valid stationary distributions were computed.")

# save results for downstream analysis
result_df = pd.DataFrame(results)
result_df.to_csv("data/stationary_distributions.csv", index=False)


print("\nStationary risk distribution (sorted by high risk):\n")
print(result_df.sort_values("high_risk").reset_index(drop=True))
