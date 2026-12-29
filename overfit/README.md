# Earlier years against later years

Five of the strategies in this repo, each run on an earlier and a later period with the same fixed rules, plus one EMA cross tuned on purpose to show what overfitting looks like. Same costs as the main table: 0.05% per order, 2 ticks of slippage, 50% of equity per entry, 50,000 USD start.

Not trading advice. A result here is only what the engine printed on the day it ran.

## How the windows work

Each file in `pine/` is a strategy from `strategies/` with one change: new entries only happen between `fromT` and `toT`, and an open trade is closed when the window ends. The engine runs the whole available history, the window decides when the rules may enter.

Splits: SPY daily at Jan 1, 2022, SPY hourly at Jul 1, 2024, BTC-USD daily at Apr 1, 2024. The `bh__` files hold the asset for the same windows with no costs.

I had seen each strategy's whole-history result before choosing the splits, so this is a stability check, not a blind test.

## Results

[results/periods.md](results/periods.md): trades, net %, win %, max drawdown and buy and hold for every strategy, market and period. Net % is net profit plus any trade still open on the last bar. Where the tester printed "too few to trust" the line is in the Note column.

[results/grid.md](results/grid.md): the over-tuned illustration. EMA cross on SPY hourly, fast 5, 10, 20, 30 against slow 50, 100, 200. Ranked on Dec 31, 2021 to Jun 30, 2024, then run on Jul 1, 2024 to Dec 29, 2026. It is an illustration, not a strategy.

Every figure comes from the raw Strategy Tester text in `results/raw/`. `python tools/build_results.py` rebuilds the tables from it.

## Rerun

`tools/runall.py <file> <symbol> <timeframe> <tag>` measures one file through the logged-out Sidechair editor (set `RD_CDP` to a browser debugging port). `tools/matrix.py` and `tools/grid.py` run the full sets. Each `pine/` file also compiles in TradingView's public Pine compiler; checks are in `results/compile/`.

Or paste a file into the [Sidechair chart](https://sidechair.trading/pine?ref=gh-pine-v6-strategies-tested) and read the Strategy Tester.
