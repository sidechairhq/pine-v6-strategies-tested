# Parses the saved Strategy Tester text in results/raw into results/results.json, results.csv and results.md. Nothing typed by hand.
import re, json, pathlib, csv, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "results" / "raw"
def num(s):
    s = s.replace("−", "-").replace(",", "").replace("+", "")
    return float(s)
def parse(txt):
    t = txt.replace("−", "-")
    h = re.search(r"Compare \| (?:Share results \| )?(?P<head>.*?) \| Net profit", t)
    head = h.group("head")
    m = re.search(r"([+-][\d.]+)% on (\S+) (\S+), (\w+ \d+, \d{4}) to (\w+ \d+, \d{4})\. Buy and hold: ([+-][\d.]+)%", head)
    g = lambda pat: re.search(pat, t)
    net = g(r"Net profit \| ([\d,.-]+) USD \| ([\d.-]+)%")
    opn = g(r"Open profit \| ([\d,.-]+) USD")
    dd = g(r"Max drawdown \| ([\d,.]+) USD \| ([\d.]+)%")
    tr = g(r"Total trades \| (\d+)")
    win = g(r"Percent profitable \| ([\d.]+)%")
    pf = g(r"Profit factor \| ([\d.]+|\S+)")
    few = re.search(r"Only \d+ closed trades?, too few to trust\.", head)
    first = "Its first trade is still open." in head
    r = dict(headline_pct=float(m.group(1)), engine_symbol=m.group(2), tf=m.group(3), start=m.group(4), end=m.group(5), bh_full_pct=float(m.group(6)),
             net_usd=num(net.group(1)), net_pct=num(net.group(2)), open_usd=num(opn.group(1)),
             dd_usd=num(dd.group(1)), dd_pct=num(dd.group(2)), trades=int(tr.group(1)),
             win_pct=float(win.group(1)) if win else None, pf=float(pf.group(1)) if pf and re.match(r"[\d.]+$", pf.group(1)) else None,
             few_trades_line=few.group(0) if few else None, first_trade_open=first)
    r["total_pct"] = round((r["net_usd"] + r["open_usd"]) / 50000 * 100, 2)   # net plus any trade still open on the last bar
    return r
rows = {}
for f in sorted(RAW.glob("*.txt")):
    if f.name.endswith(".fail.txt"): continue
    try: rows[f.stem] = parse(f.read_text(encoding="utf-8"))
    except Exception as e: print("PARSE FAIL", f.name, f.read_text(encoding="utf-8")[:300]); continue
    rows[f.stem]["raw"] = f"results/raw/{f.name}"
json.dump(rows, open(ROOT / "results" / "results.json", "w", encoding="utf-8"), indent=1)
print(len(rows), "runs parsed")

# ---- period table (strategy runs and buy-and-hold windows) ----
PER = {("SPY", "1D"): ("Jan 3, 2017 to Dec 31, 2021", "Jan 1, 2022 to Dec 28, 2026"),
       ("SPY", "1h"): ("Dec 31, 2021 to Jun 30, 2024", "Jul 1, 2024 to Dec 29, 2026"),
       ("BTC-USD", "1D"): ("Jul 8, 2021 to Mar 31, 2024", "Apr 1, 2024 to Dec 29, 2026")}
NAMES = {"03-rsi2-mean-reversion": "RSI(2) mean reversion", "04-donchian-breakout": "Donchian breakout", "06-atr-trailing-trend": "ATR trailing trend",
         "02-ema-cross": "EMA cross (20/50)", "05-bollinger-reversion": "Bollinger reversion"}
ORDER = [("03-rsi2-mean-reversion", "SPY", "1D"), ("04-donchian-breakout", "SPY", "1D"), ("06-atr-trailing-trend", "SPY", "1D"),
         ("02-ema-cross", "SPY", "1h"), ("05-bollinger-reversion", "SPY", "1h"), ("03-rsi2-mean-reversion", "BTC-USD", "1D"), ("04-donchian-breakout", "BTC-USD", "1D")]
def sp(x): return f"{x:+.2f}%".replace("-", "−") if x else "0.00%"
out = []
for name, sym, tf in ORDER:
    for i, per in enumerate(("fit", "held")):
        r = rows[f"{name}__{sym}__{tf}__{per}"]; b = rows[f"bh__{sym}__{tf}__{per}"]
        out.append(dict(strategy=NAMES[name], market=f"{sym} {tf}", period="earlier" if per == "fit" else "later", dates=PER[(sym, tf)][i],
                        trades=r["trades"], net_pct=r["total_pct"], closed_net_pct=r["net_pct"], open_usd=r["open_usd"], win_pct=r["win_pct"], dd_pct=r["dd_pct"],
                        pf=r["pf"], bh_pct=b["total_pct"], few=r["few_trades_line"]))
json.dump(out, open(ROOT / "results" / "periods.json", "w", encoding="utf-8"), indent=1)
with open(ROOT / "results" / "periods.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
L = ["| Strategy | Market | Period | Dates | Trades | Net % | Win % | Max DD % | Buy and hold % | Note |", "|---|---|---|---|---:|---:|---:|---:|---:|---|"]
for o in out:
    note = o["few"] or ""
    if o["open_usd"]: note = (note + " " if note else "") + f"Includes a trade still open on the last bar ({o['open_usd']:,.2f} USD); closed trades alone: {sp(o['closed_net_pct'])}."
    L.append(f"| {o['strategy']} | {o['market']} | {o['period']} | {o['dates']} | {o['trades']} | {sp(o['net_pct'])} | {o['win_pct']:.2f}% | {o['dd_pct']:.2f}% | {sp(o['bh_pct'])} | {note} |")
(ROOT / "results" / "periods.md").write_text("\n".join(L) + "\n", encoding="utf-8")
# ---- grid ----
g = {}
for k, v in rows.items():
    m = re.match(r"grid-ema__SPY__1h__f(\d+)s(\d+)__(fit|held)$", k)
    if m: g.setdefault((int(m[1]), int(m[2])), {})[m[3]] = v
gl = sorted(g.items(), key=lambda kv: -kv[1]["fit"]["total_pct"])
held_rank = {k: i + 1 for i, (k, _) in enumerate(sorted(g.items(), key=lambda kv: -kv[1]["held"]["total_pct"]))}
gout = [dict(fit_rank=i + 1, fast=f, slow=s, fit_trades=d["fit"]["trades"], fit_net_pct=d["fit"]["total_pct"], fit_dd_pct=d["fit"]["dd_pct"],
             held_rank=held_rank[(f, s)], held_trades=d["held"]["trades"], held_net_pct=d["held"]["total_pct"], held_dd_pct=d["held"]["dd_pct"]) for i, ((f, s), d) in enumerate(gl)]
json.dump(gout, open(ROOT / "results" / "grid.json", "w", encoding="utf-8"), indent=1)
G = ["| Rank on earlier years | Fast EMA | Slow EMA | Earlier trades | Earlier net % | Earlier max DD % | Later trades | Later net % | Later max DD % | Rank on later years |", "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
for o in gout:
    G.append(f"| {o['fit_rank']} | {o['fast']} | {o['slow']} | {o['fit_trades']} | {sp(o['fit_net_pct'])} | {o['fit_dd_pct']:.2f}% | {o['held_trades']} | {sp(o['held_net_pct'])} | {o['held_dd_pct']:.2f}% | {o['held_rank']} |")
(ROOT / "results" / "grid.md").write_text("\n".join(G) + "\n", encoding="utf-8")
print("tables written")
