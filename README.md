Long-Term Stock Risk Analysis Using Markov Chains

## Overview
This project analyzes long-term risk characteristics of publicly traded stocks by modeling market regimes and their persistence over time.
Instead of predicting prices or short-term trading signals, the focus is on understanding how often and how long stocks remain in high-risk states.
The analysis uses historical market data, statistical risk measures, and Markov chains to estimate long-run exposure to unfavorable risk regimes across different companies.

## Data
- Daily historical stock price data (Open, High, Low, Close, Volume)
- List of stock tickers with sector classification
- Data sourced from publicly available financial market data providers
- Each stock is processed independently to avoid cross-asset interference

## Methology
- Feature engineering
    - Daily returns
    - Rolling 60-day volatility
    - Rolling drawdowns
- Risk regime definition
    - Three discrete regimes: low risk, medium risk and high risk
    - Regimes defined using volatility-based thresholds
- Markov Chain Modeling
    - Regime transitions modeled as a discrete-time Markov chain
    - Empirical transition matrices estimated from historical data
    - Stationary distributions computed to estimate long-run regime occupancy
    - For some stocks, volatility regimes exhibit near-absorbing behavior;
      stationary distributions are therefore computed using an eigenvector-based solution for numerical stability.

## Results
The model produces several long-term risk indicators for each stock:
- Long-run probability of being in a high-risk regime
- Frequency of transitions into high-risk states
- Average duration of high-risk episodes
- Composite risk score combining regime probability, frequency, and persistence
The results show that stocks with similar overall risk exposure can exhibit very different regime dynamics, 
highlighting differences between persistent risk and frequent but short-lived stress periods

## How to Run
Run the following scripts from the project root in the given order:
1. pip install -r requirements.txt
2. python src/download_prices.py
3. python src/features.py
4. python src/markov_states.py
5. python src/stationary.py
*6. python src/exit_times.py
*7. python src/combine_metrics.py

*Optional scripts for exit-time analysis and composite risk scoring
