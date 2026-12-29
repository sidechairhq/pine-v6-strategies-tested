# Results

Every run is below, losers included. Numbers are copied by `tools/build_results.py` from the raw text in `results/raw/`; nothing is typed by hand.

- Engine: the free logged-out Pine editor at sidechair.trading/pine, strategy loaded from the address, nothing stored.
- The logged-out window ends on the day you run it. These runs ended on **Dec 29, 2026** (daily SPY bars end Dec 28, the last close). Run it again later and the window and every number move.
- Each file: 50,000 USD start, 50% of equity per entry, 0.05% commission per order, 2 ticks slippage. Costs are the same on every market.
- Net profit is the engine's closed-trade figure; Net % is shown next to it. Buy and hold is over the same window.

No run printed the engine's "Only N closed trades, too few to trust" line: every run has 30 or more trades.

## With costs (what the files ship with)

| Strategy | Market | Engine window | Total trades | Net profit | Net % | Win % | Max drawdown | Profit factor | Buy and hold |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| [Opening range breakout](strategies/01-opening-range-breakout.pine) | QQQ 5m | Dec 30, 2025 to Dec 29, 2026 | 250 | -7,016.56 USD | -14.03% | 40.00% | 8,716.68 USD (17.27%) | 0.645 | +9.30% |
| [Opening range breakout](strategies/01-opening-range-breakout.pine) | SPY 5m | Dec 30, 2025 to Dec 29, 2026 | 249 | -4,254.99 USD | -8.51% | 38.55% | 5,825.24 USD (11.56%) | 0.693 | +7.30% |
| [EMA cross](strategies/02-ema-cross.pine) | SPY 1h | Dec 31, 2021 to Dec 29, 2026 | 393 | -14,440.27 USD | -28.88% | 28.24% | 19,273.02 USD (35.90%) | 0.742 | +55.20% |
| [EMA cross](strategies/02-ema-cross.pine) | BTC-USD 1h | Dec 30, 2025 to Dec 29, 2026 | 159 | +6,346.27 USD | +12.69% | 30.82% | 8,633.94 USD (14.46%) | 1.145 | -44.40% |
| [RSI(2) mean reversion](strategies/03-rsi2-mean-reversion.pine) | SPY 1D | Jan 3, 2017 to Dec 28, 2026 | 82 | +5,659.02 USD | +11.32% | 68.29% | 3,923.77 USD (7.84%) | 1.567 | +228.20% |
| [RSI(2) mean reversion](strategies/03-rsi2-mean-reversion.pine) | BTC-USD 1D | Jul 8, 2021 to Dec 29, 2026 | 44 | +16,826.17 USD | +33.65% | 75.00% | 9,615.36 USD (15.06%) | 2.855 | +42.50% |
| [Donchian breakout](strategies/04-donchian-breakout.pine) | SPY 1D | Jan 3, 2017 to Dec 28, 2026 | 82 | +2,670.69 USD | +5.34% | 39.02% | 6,225.36 USD (11.00%) | 1.085 | +228.20% |
| [Donchian breakout](strategies/04-donchian-breakout.pine) | BTC-USD 1D | Jul 8, 2021 to Dec 29, 2026 | 57 | +1,916.09 USD | +3.83% | 40.35% | 15,800.71 USD (26.93%) | 1.026 | +42.70% |
| [Bollinger reversion](strategies/05-bollinger-reversion.pine) | SPY 1h | Dec 31, 2021 to Dec 29, 2026 | 706 | -17,250.75 USD | -34.50% | 57.37% | 17,412.54 USD (34.77%) | 0.697 | +55.20% |
| [Bollinger reversion](strategies/05-bollinger-reversion.pine) | BTC-USD 1h | Dec 30, 2025 to Dec 29, 2026 | 308 | -21,067.87 USD | -42.14% | 60.06% | 21,814.88 USD (43.47%) | 0.568 | -44.50% |
| [ATR trailing trend](strategies/06-atr-trailing-trend.pine) | SPY 1D | Jan 3, 2017 to Dec 28, 2026 | 65 | +9,440.11 USD | +18.88% | 44.62% | 4,673.16 USD (8.72%) | 1.451 | +228.20% |
| [ATR trailing trend](strategies/06-atr-trailing-trend.pine) | BTC-USD 1h | Dec 30, 2025 to Dec 29, 2026 | 208 | -1,775.82 USD | -3.55% | 34.13% | 8,563.39 USD (15.78%) | 0.960 | -44.50% |
| [VWAP reversion](strategies/07-vwap-reversion.pine) | SPY 5m | Dec 30, 2025 to Dec 29, 2026 | 1404 | -23,804.39 USD | -47.61% | 28.63% | 23,816.28 USD (47.63%) | 0.348 | +7.30% |
| [VWAP reversion](strategies/07-vwap-reversion.pine) | BTC-USD 15m | Oct 1, 2026 to Dec 29, 2026 | 376 | -8,112.41 USD | -16.22% | 48.67% | 9,162.06 USD (18.14%) | 0.738 | -42.20% |

## Same files, commission 0 and slippage 0

Measured the same way (`tools/run_all.py --nocost`). It shows how much of each result is trading cost.

| Strategy | Market | Engine window | Total trades | Net profit | Net % | Win % | Max drawdown | Profit factor | Buy and hold |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| [Opening range breakout](strategies/01-opening-range-breakout.pine) | QQQ 5m | Dec 30, 2025 to Dec 29, 2026 | 250 | -1,030.26 USD | -2.06% | 43.60% | 4,676.27 USD (9.04%) | 0.941 | +9.30% |
| [Opening range breakout](strategies/01-opening-range-breakout.pine) | SPY 5m | Dec 30, 2025 to Dec 29, 2026 | 249 | +2,040.67 USD | +4.08% | 44.58% | 1,992.76 USD (3.86%) | 1.186 | +7.30% |
| [EMA cross](strategies/02-ema-cross.pine) | SPY 1h | Dec 31, 2021 to Dec 29, 2026 | 393 | -6,089.45 USD | -12.18% | 31.04% | 13,784.67 USD (24.99%) | 0.888 | +55.20% |
| [EMA cross](strategies/02-ema-cross.pine) | BTC-USD 1h | Dec 30, 2025 to Dec 29, 2026 | 159 | +11,002.51 USD | +22.01% | 30.82% | 8,379.45 USD (13.28%) | 1.259 | -44.40% |
| [RSI(2) mean reversion](strategies/03-rsi2-mean-reversion.pine) | SPY 1D | Jan 3, 2017 to Dec 28, 2026 | 82 | +8,202.48 USD | +16.40% | 75.61% | 3,478.96 USD (6.95%) | 1.862 | +228.20% |
| [RSI(2) mean reversion](strategies/03-rsi2-mean-reversion.pine) | BTC-USD 1D | Jul 8, 2021 to Dec 29, 2026 | 44 | +18,323.98 USD | +36.65% | 75.00% | 9,662.09 USD (14.96%) | 3.071 | +43.20% |
| [Donchian breakout](strategies/04-donchian-breakout.pine) | SPY 1D | Jan 3, 2017 to Dec 28, 2026 | 82 | +5,081.91 USD | +10.16% | 39.02% | 5,801.38 USD (10.10%) | 1.166 | +228.20% |
| [Donchian breakout](strategies/04-donchian-breakout.pine) | BTC-USD 1D | Jul 8, 2021 to Dec 29, 2026 | 57 | +3,436.15 USD | +6.87% | 40.35% | 15,566.86 USD (26.15%) | 1.047 | +43.20% |
| [Bollinger reversion](strategies/05-bollinger-reversion.pine) | SPY 1h | Dec 31, 2021 to Dec 29, 2026 | 706 | -2,354.77 USD | -4.71% | 61.19% | 6,760.75 USD (13.48%) | 0.961 | +55.20% |
| [Bollinger reversion](strategies/05-bollinger-reversion.pine) | BTC-USD 1h | Dec 30, 2025 to Dec 29, 2026 | 308 | -16,252.05 USD | -32.50% | 62.66% | 17,844.95 USD (35.18%) | 0.675 | -44.40% |
| [ATR trailing trend](strategies/06-atr-trailing-trend.pine) | SPY 1D | Jan 3, 2017 to Dec 28, 2026 | 65 | +11,578.21 USD | +23.16% | 46.15% | 4,181.76 USD (7.70%) | 1.571 | +228.20% |
| [ATR trailing trend](strategies/06-atr-trailing-trend.pine) | BTC-USD 1h | Dec 30, 2025 to Dec 29, 2026 | 208 | +3,508.62 USD | +7.02% | 35.58% | 6,612.89 USD (12.10%) | 1.081 | -44.40% |
| [VWAP reversion](strategies/07-vwap-reversion.pine) | SPY 5m | Dec 30, 2025 to Dec 29, 2026 | 1404 | +3,601.19 USD | +7.20% | 52.64% | 1,757.74 USD (3.21%) | 1.121 | +7.30% |
| [VWAP reversion](strategies/07-vwap-reversion.pine) | BTC-USD 15m | Oct 1, 2026 to Dec 29, 2026 | 376 | +551.95 USD | +1.10% | 58.78% | 2,874.68 USD (5.51%) | 1.018 | -42.20% |
