import gen, runall, pathlib, json
P = pathlib.Path(__file__).resolve().parent.parent / "pine"
FAR_PAST, FAR_FUTURE = (2000,1,1), (2035,1,1)
MARKETS = {  # sym, tf, split date (first day of held back period)
 ("SPY","1D"): (2022,1,1),
 ("SPY","1h"): (2024,7,1),
 ("BTC-USD","1D"): (2024,4,1),
}
RUNS = [("03-rsi2-mean-reversion","SPY","1D"),("04-donchian-breakout","SPY","1D"),("06-atr-trailing-trend","SPY","1D"),
        ("02-ema-cross","SPY","1h"),("05-bollinger-reversion","SPY","1h"),
        ("03-rsi2-mean-reversion","BTC-USD","1D"),("04-donchian-breakout","BTC-USD","1D")]
def windows(split): return {"fit": (FAR_PAST, split), "held": (split, FAR_FUTURE)}
if __name__ == "__main__":
    for (sym, tf), split in MARKETS.items():
        for per, (f, t) in windows(split).items():
            p = P / f"bh__{sym}__{tf}__{per}.pine"; p.write_text(gen.bh(f, t), encoding="utf-8")
            runall.run(p, sym, tf, f"bh__{sym}__{tf}__{per}"); print("done", p.name, flush=True)
    for name, sym, tf in RUNS:
        for per, (f, t) in windows(MARKETS[(sym, tf)]).items():
            p = P / f"{name}__{sym}__{tf}__{per}.pine"; p.write_text(gen.build(name, f, t), encoding="utf-8")
            runall.run(p, sym, tf, f"{name}__{sym}__{tf}__{per}"); print("done", p.name, flush=True)
