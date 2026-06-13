# Mutual Fund Performance Analytics - Day 4 Task

This project solves the assigned **Fund Performance Analytics** task for the Bluestock Mutual Fund Analytics capstone.

## Task Covered
- Daily returns for all 40 schemes
- Return distribution validation
- CAGR for 1 year, 3 years, and 5 years
- Sharpe Ratio using annual risk-free rate of 6.5%
- Sortino Ratio using downside deviation
- Alpha and Beta vs NIFTY100 using OLS regression
- Maximum Drawdown with peak/trough/recovery dates
- Fund Scorecard from 0-100 using the assigned weighted formula
- Benchmark comparison chart for top 5 funds vs NIFTY50 and NIFTY100
- Tracking error for top 5 funds

## Main Deliverables
- `notebooks/Performance_Analytics.ipynb`
- `outputs/fund_scorecard.csv`
- `outputs/alpha_beta.csv`
- `outputs/benchmark_comparison_chart.png`
- Extra outputs: `cagr_report.csv`, `sharpe_values.csv`, `sortino_values.csv`, `max_drawdown.csv`, `tracking_error.csv`, `returns_computed.csv`

## How to Run
```bash
pip install -r requirements.txt
jupyter notebook notebooks/Performance_Analytics.ipynb
```

## Notes
The source data covers NAV history from 2022-01-03 to 2026-05-29. Since the data has about 4.4 years of NAV history, the `5yr` CAGR column is computed using the full available history and the actual year span is recorded in `5yr_actual_years`.
