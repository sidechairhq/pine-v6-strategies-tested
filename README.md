# Pine Script v6 strategies, tested

![6 of 14 runs ended positive with costs. Buy and hold beat all 7 SPY runs. Best RSI(2) on BTC-USD 1D, worst VWAP on SPY 5m.](assets/headline.png)

Seven classic strategies written in Pine Script v6, each measured on two markets, every run published, losers included.

They are examples to learn from and fork. Not trading advice, and a result here is only what the engine printed for its window on one day.

## All 14 runs

![Net profit for each of the 14 runs, 7 strategies on 2 markets](assets/results-card.png)

## The strategies

**[Opening range breakout](strategies/01-opening-range-breakout.pine)**

- QQQ 5m: net -14.03%, win 40.0%, max drawdown 17.3%<br>250 trades, profit factor 0.65, Dec 30, 2025 to Dec 29, 2026
- SPY 5m: net -8.51%, win 38.5%, max drawdown 11.6%<br>249 trades, profit factor 0.69, Dec 30, 2025 to Dec 29, 2026

**[EMA cross](strategies/02-ema-cross.pine)**

- SPY 1h: net -28.88%, win 28.2%, max drawdown 35.9%<br>393 trades, profit factor 0.74, Dec 31, 2021 to Dec 29, 2026
- BTC-USD 1h: net +12.69%, win 30.8%, max drawdown 14.5%<br>159 trades, profit factor 1.15, Dec 30, 2025 to Dec 29, 2026

**[RSI(2) mean reversion](strategies/03-rsi2-mean-reversion.pine)**

- SPY 1D: net +11.32%, win 68.3%, max drawdown 7.8%<br>82 trades, profit factor 1.57, Jan 3, 2017 to Dec 28, 2026
- BTC-USD 1D: net +33.65%, win 75.0%, max drawdown 15.1%<br>44 trades, profit factor 2.85, Jul 8, 2021 to Dec 29, 2026

**[Donchian breakout](strategies/04-donchian-breakout.pine)**

- SPY 1D: net +5.34%, win 39.0%, max drawdown 11.0%<br>82 trades, profit factor 1.08, Jan 3, 2017 to Dec 28, 2026
- BTC-USD 1D: net +3.83%, win 40.4%, max drawdown 26.9%<br>57 trades, profit factor 1.03, Jul 8, 2021 to Dec 29, 2026

**[Bollinger reversion](strategies/05-bollinger-reversion.pine)**

- SPY 1h: net -34.50%, win 57.4%, max drawdown 34.8%<br>706 trades, profit factor 0.70, Dec 31, 2021 to Dec 29, 2026
- BTC-USD 1h: net -42.14%, win 60.1%, max drawdown 43.5%<br>308 trades, profit factor 0.57, Dec 30, 2025 to Dec 29, 2026

**[ATR trailing trend](strategies/06-atr-trailing-trend.pine)**

- SPY 1D: net +18.88%, win 44.6%, max drawdown 8.7%<br>65 trades, profit factor 1.45, Jan 3, 2017 to Dec 28, 2026
- BTC-USD 1h: net -3.55%, win 34.1%, max drawdown 15.8%<br>208 trades, profit factor 0.96, Dec 30, 2025 to Dec 29, 2026

**[VWAP reversion](strategies/07-vwap-reversion.pine)**

- SPY 5m: net -47.61%, win 28.6%, max drawdown 47.6%<br>1404 trades, profit factor 0.35, Dec 30, 2025 to Dec 29, 2026
- BTC-USD 15m: net -16.22%, win 48.7%, max drawdown 18.1%<br>376 trades, profit factor 0.74, Oct 1, 2026 to Dec 29, 2026

Windows end on **Dec 29, 2026**, the day these were run (daily SPY ends at its last close, Dec 28). Costs in every file: 0.05% commission per order, 2 ticks slippage, 50% of equity per entry, 50,000 USD start. All numbers, dates and the raw engine text for each run are in [RESULTS.md](RESULTS.md) and `results/raw/`.

6 of 14 runs ended in profit with costs. With commission and slippage set to zero, 10 of 14 did, so a lot of what you see is cost: the opening range breakout on SPY is -8.51% as shipped and +4.08% with no costs (same 249 trades). The 5-minute and 1-hour runs trade the most, so costs hit them hardest.

## What each file shows

| File | Pine pieces worth reading |
|---|---|
| [01 Opening range breakout](strategies/01-opening-range-breakout.pine) | New York session time with `hour(time, tz)`, `var` state per day, `strategy.exit` with both a stop and a limit |
| [02 EMA cross](strategies/02-ema-cross.pine) | `ta.crossover` and `ta.crossunder`, reversing between long and short |
| [03 RSI(2) mean reversion](strategies/03-rsi2-mean-reversion.pine) | A trend filter on entries, `strategy.close` on an indicator exit |
| [04 Donchian breakout](strategies/04-donchian-breakout.pine) | Channel on `[1]` so a bar never breaks its own high, separate entry and exit lengths |
| [05 Bollinger reversion](strategies/05-bollinger-reversion.pine) | `ta.stdev` bands, fading the move with the middle line as the only exit |
| [06 ATR trailing trend](strategies/06-atr-trailing-trend.pine) | A stop that only moves toward price, kept in `var` floats and passed to `strategy.exit` |
| [07 VWAP reversion](strategies/07-vwap-reversion.pine) | `ta.vwap` with a daily anchor and bands, `timeframe.change("D")` to flatten each day |

## How to run them

1. Open a file in `strategies/` and copy it.
2. Paste it into any Pine v6 editor and add it to a chart. Set the market and timeframe from the table.
3. Or use the [free Sidechair chart](https://sidechair.trading/pine?ref=gh-pine-v6-strategies-tested), which runs Pine v6 and the Strategy Tester without an account. [run_in_sidechair.md](run_in_sidechair.md) has one link per strategy, set to the markets above.

Each file starts with `//@version=6` and compiles clean in TradingView's public Pine compiler. Inputs sit at the top of every file.

## Limits you should know

- The logged-out engine holds a window that depends on the timeframe: about a year of 5-minute bars, a year (BTC) to five years (SPY) of 1-hour bars, about three months of BTC 15-minute bars. The window moves every day, so your numbers will not match these.
- The strategies use textbook defaults. None is tuned, and the same cost model is used for stocks and BTC. The [overfit](overfit/README.md) folder reruns five of them on an earlier and a later period.
- Costs are blunt. 0.05% per order is close to a crypto taker fee and heavy for SPY and QQQ.
- SPY and QQQ shorts assume the borrow is free and always available.
- Daily SPY bars end on the last closed session.
- Other platforms use their own fill and data rules. Expect different numbers there.
- Buy and hold beat every SPY run in the table.

## License

MIT. See [LICENSE](LICENSE). Copyright Sidechair.
