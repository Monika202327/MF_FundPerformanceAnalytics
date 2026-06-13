# Performance Analytics Summary

## Dataset
- Funds analysed: 40
- NAV rows: 46,000
- NAV date range: 2022-01-03 to 2026-05-29
- Benchmarks used: NIFTY50 and NIFTY100

## Top 5 Funds by Composite Score

|   amfi_code | scheme_name                                        |   fund_score_0_100 |   cagr_3yr_pct |   sharpe_ratio |   alpha_annual_pct |   expense_ratio_pct |   max_drawdown_pct |
|------------:|:---------------------------------------------------|-------------------:|---------------:|---------------:|-------------------:|--------------------:|-------------------:|
|      148567 | Mirae Asset Large Cap Fund - Regular - Growth      |              86.25 |        33.992  |        1.63744 |            26.9838 |                1.46 |           -11.2657 |
|      120505 | ICICI Pru Midcap Fund - Regular - Growth           |              82.25 |        31.7692 |        1.29659 |            29.2636 |                1.36 |           -18.1885 |
|      120843 | Kotak Flexicap Fund - Regular - Growth             |              82    |        29.5751 |        1.45891 |            27.3305 |                1.45 |           -12.974  |
|      100033 | HDFC Mid-Cap Opportunities Fund - Regular - Growth |              80.75 |        32.434  |        1.18436 |            27.1954 |                1.38 |           -16.2172 |
|      120504 | ICICI Pru Bluechip Fund - Direct - Growth          |              80    |        32.4789 |        1.1065  |            21.1948 |                0.8  |           -12.5883 |

## Formula Used
Composite Score = 30% × 3yr return rank + 25% × Sharpe rank + 20% × Alpha rank + 15% × Expense ratio inverse rank + 10% × Max Drawdown inverse rank.

## Important Output Files
- fund_scorecard.csv: final ranking table
- alpha_beta.csv: OLS alpha and beta vs NIFTY100
- benchmark_comparison_chart.png: top 5 funds vs benchmarks
- tracking_error.csv: annualized tracking error for top 5 funds
