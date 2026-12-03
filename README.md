# The 3-Sigma Illusion in Financial Markets

A quantitative research project proving the failure of rolling Z-score anomalies in live trading systems. 

## The Hypothesis
Quantitative trading desks often rely on the 3-sigma rule for anomaly detection, expecting a 0.27% false-alarm rate. This project proves that standard rolling Z-scores fail for two reasons:
1. **Engineering Failure (Small Samples):** Small lookback windows cause variance estimation instability. Furthermore, Samuelson's Inequality ($Z_{max} = \frac{n-1}{\sqrt{n}}$) proves that a 10-period window is mathematically blinded from ever triggering a 3-sigma alarm.
2. **Statistical Failure (Fat Tails):** Real financial markets follow fat-tailed distributions. Even with a 500-day window, the false alarm rate on the S&P 500 is over 2.0%, more than 7x the theoretical expectation.

## Empirical Results
![S&P 500 Results](sp500_results.png)

## Methodology
To process decades of market data without $O(N)$ lag or catastrophic floating-point cancellation, the core engine uses a strictly $O(1)$ sliding-window implementation of **Welford's Algorithm**.

## Files
* `rolling_stats.py`: The $O(1)$ Welford variance engine.
* `run_experiment.py`: Pulls 24 years of S&P 500 data via `yfinance` and calculates failure rates.
* `sp500_results.png`: Plotted results of the empirical test.