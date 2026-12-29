# Runs every strategy file on its two instruments through the Sidechair engine (logged-out editor, nothing stored)
# and writes the raw printed Strategy Tester text next to each screenshot. Needs a Chromium with a debugging port in RD_CDP.
# Usage: python run_all.py tools/measure.py [--nocost] [run tags...]
# --nocost runs the same files with commission 0 and slippage 0 and writes to results/nocost/.
import subprocess, sys, pathlib, os
root = pathlib.Path(__file__).resolve().parent.parent
RUNS = [
    ("01-opening-range-breakout", "SPY", "5m"), ("01-opening-range-breakout", "QQQ", "5m"),
    ("02-ema-cross", "SPY", "1h"), ("02-ema-cross", "BTC-USD", "1h"),
    ("03-rsi2-mean-reversion", "SPY", "1D"), ("03-rsi2-mean-reversion", "BTC-USD", "1D"),
    ("04-donchian-breakout", "SPY", "1D"), ("04-donchian-breakout", "BTC-USD", "1D"),
    ("05-bollinger-reversion", "SPY", "1h"), ("05-bollinger-reversion", "BTC-USD", "1h"),
    ("06-atr-trailing-trend", "SPY", "1D"), ("06-atr-trailing-trend", "BTC-USD", "1h"),
    ("07-vwap-reversion", "SPY", "5m"), ("07-vwap-reversion", "BTC-USD", "15m"),
]
measure = sys.argv[1]
args = sys.argv[2:]
nocost = "--nocost" in args
only = [a for a in args if a != "--nocost"]
out = root / "results" / ("nocost" if nocost else "")
(out / "raw").mkdir(parents=True, exist_ok=True)
(out / "shots").mkdir(parents=True, exist_ok=True)
tmp = pathlib.Path(os.environ.get("TEMP", ".")) / "pine-v6-nocost"
tmp.mkdir(exist_ok=True)
for name, sym, tf in RUNS:
    tag = f"{name}__{sym}__{tf}"
    if only and tag not in only:
        continue
    raw = out / "raw" / f"{tag}.txt"
    shot = out / "shots" / f"{tag}.png"
    src = root / "strategies" / f"{name}.pine"
    if nocost:
        text = src.read_text(encoding="utf-8").replace("commission_value = 0.05, slippage = 2", "commission_value = 0, slippage = 0")
        src = tmp / f"{name}.pine"
        src.write_text(text, encoding="utf-8")
    r = subprocess.run([sys.executable, measure, str(src), sym, tf, str(shot)],
                       capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
    raw.write_text(r.stdout + (("\nSTDERR " + r.stderr[-400:]) if r.returncode else ""), encoding="utf-8")
    print(tag, r.returncode, flush=True)
