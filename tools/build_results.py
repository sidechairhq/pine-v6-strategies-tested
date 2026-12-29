# Builds results/results.json, results/nocost/results.json and RESULTS.md from the raw engine text files only.
# Usage: python build_results.py   (run from anywhere; paths are relative to the repo root)
import re, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
RUNS = [
    ("01-opening-range-breakout", "Opening range breakout"), ("02-ema-cross", "EMA cross"),
    ("03-rsi2-mean-reversion", "RSI(2) mean reversion"), ("04-donchian-breakout", "Donchian breakout"),
    ("05-bollinger-reversion", "Bollinger reversion"), ("06-atr-trailing-trend", "ATR trailing trend"),
    ("07-vwap-reversion", "VWAP reversion"),
]
NUM = r"([\u2212+\-]?[\d,]*\.?\d+)"

def n(x):
    return float(x.replace("\u2212", "-").replace(",", "").replace("+", ""))

def parse(path):
    t = path.read_text(encoding="utf-8")
    d = {}
    m = re.search(NUM + r"% on (\S+) (\S+), (\w+ \d+, \d+) to (\w+ \d+, \d+)\. Buy and hold: " + NUM + "%", t)
    d["headline_pct"], d["engine_symbol"], d["tf"], d["start"], d["end"], d["bh_pct"] = n(m[1]), m[2], m[3], m[4], m[5], n(m[6])
    m = re.search(r"Net profit \| " + NUM + r" USD \| " + NUM + "%", t); d["net_usd"], d["net_pct"] = n(m[1]), n(m[2])
    m = re.search(r"Open profit \| " + NUM + " USD", t); d["open_usd"] = n(m[1])
    m = re.search(r"Max drawdown \| ([\d,.]+) USD \| ([\d.]+)%", t); d["dd_usd"], d["dd_pct"] = n(m[1]), n(m[2])
    d["trades"] = int(re.search(r"Total trades \| ([\d,]+)", t)[1].replace(",", ""))
    d["win_pct"] = n(re.search(r"Percent profitable \| ([\d.]+)%", t)[1])
    d["pf"] = n(re.search(r"Profit factor \| ([\d.]+)", t)[1])
    m = re.search(r"Only \d+ closed trades[^|]*", t); d["few_trades_line"] = m[0].strip() if m else None
    return d

def collect(sub):
    out = []
    for f in sorted((root / "results" / sub / "raw").glob("*.txt")) if sub else sorted((root / "results" / "raw").glob("*.txt")):
        name, sym, tf = f.stem.split("__")
        r = parse(f); r.update(file=name, asked_symbol=sym, raw=str(f.relative_to(root)).replace("\\", "/"))
        out.append(r)
    return sorted(out, key=lambda r: (r["file"], r["asked_symbol"] != "SPY" and r["asked_symbol"] != "QQQ", r["asked_symbol"]))

def fp(x, pct=False):
    s = f"{x:+,.2f}" if not pct else f"{x:+.2f}%"
    return s.replace("+-", "-")

def row_label(file):
    return dict(RUNS)[file]

main, nc = collect(""), collect("nocost")
(root / "results" / "results.json").write_text(json.dumps(main, indent=1), encoding="utf-8")
(root / "results" / "nocost" / "results.json").write_text(json.dumps(nc, indent=1), encoding="utf-8")

def table(rows):
    L = ["| Strategy | Market | Engine window | Total trades | Net profit | Net % | Win % | Max drawdown | Profit factor | Buy and hold |",
         "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        L.append(f"| [{row_label(r['file'])}](strategies/{r['file']}.pine) | {r['asked_symbol']} {r['tf']} | {r['start']} to {r['end']} | {r['trades']} | "
                 f"{fp(r['net_usd'])} USD | {fp(r['net_pct'], True)} | {r['win_pct']:.2f}% | {r['dd_usd']:,.2f} USD ({r['dd_pct']:.2f}%) | {r['pf']:.3f} | {fp(r['bh_pct'], True)} |")
    return "\n".join(L)

few = [r for r in main if r["few_trades_line"]]
md = ["# Results", "",
      "Every run is below, losers included. Numbers are copied by `tools/build_results.py` from the raw text in `results/raw/`; nothing is typed by hand.", "",
      "- Engine: the free logged-out Pine editor at sidechair.trading/pine, strategy loaded from the address, nothing stored.",
      "- The logged-out window ends on the day you run it. These runs ended on **Dec 29, 2026** (daily SPY bars end Dec 28, the last close). Run it again later and the window and every number move.",
      "- Each file: 50,000 USD start, 50% of equity per entry, 0.05% commission per order, 2 ticks slippage. Costs are the same on every market.",
      "- Net profit is the engine's closed-trade figure; Net % is shown next to it. Buy and hold is over the same window.", ""]
if few:
    md += ["Lines the engine printed about too few trades:", ""] + [f"- {r['file']} {r['asked_symbol']} {r['tf']}: {r['few_trades_line']}" for r in few] + [""]
else:
    md += ["No run printed the engine's \"Only N closed trades, too few to trust\" line: every run has 30 or more trades.", ""]
md += ["## With costs (what the files ship with)", "", table(main), "",
       "## Same files, commission 0 and slippage 0", "",
       "Measured the same way (`tools/run_all.py --nocost`). It shows how much of each result is trading cost.", "", table(nc), ""]
(root / "RESULTS.md").write_text("\n".join(md), encoding="utf-8")
print(len(main), "runs,", len(nc), "no-cost runs, few-trades lines:", len(few))
for r in main:
    print(r["file"], r["asked_symbol"], r["tf"], r["engine_symbol"], r["start"], "->", r["end"], r["trades"], r["net_pct"], r["win_pct"], r["dd_pct"], r["pf"])

# README: table and the two counted sentences come from the same json, so they cannot drift from RESULTS.md.
def short_blocks(rows):
    # One block per strategy, one two-line item per run, so it reads on a phone. The wide table stays in RESULTS.md.
    out = []
    for key, name in RUNS:
        runs = [r for r in rows if r["file"] == key]
        out.append(f"**[{name}](strategies/{key}.pine)**\n")
        for r in runs:
            out.append(f"- {r['asked_symbol']} {r['tf']}: net {fp(r['net_pct'], True)}, win {r['win_pct']:.1f}%, max drawdown {r['dd_pct']:.1f}%<br>"
                       f"{r['trades']} trades, profit factor {r['pf']:.2f}, {r['start']} to {r['end']}")
        out.append("")
    return "\n".join(out).rstrip()
pos, pos0 = sum(r["net_pct"] > 0 for r in main), sum(r["net_pct"] > 0 for r in nc)
orb = {r["asked_symbol"]: r for r in main if r["file"] == "01-opening-range-breakout"}
orb0 = {r["asked_symbol"]: r for r in nc if r["file"] == "01-opening-range-breakout"}
spy_beat = all(r["net_pct"] < r["bh_pct"] for r in main if r["asked_symbol"] == "SPY")
assert spy_beat
read = (f"{pos} of {len(main)} runs ended in profit with costs. With commission and slippage set to zero, {pos0} of {len(nc)} did, "
        f"so a lot of what you see is cost: the opening range breakout on SPY is {fp(orb['SPY']['net_pct'], True)} as shipped and {fp(orb0['SPY']['net_pct'], True)} with no costs "
        f"(same 249 trades). The 5-minute and 1-hour runs trade the most, so costs hit them hardest.")
t = (root / "tools" / "README.tmpl.md").read_text(encoding="utf-8")
assert orb["SPY"]["trades"] == orb0["SPY"]["trades"] == 249
(root / "README.md").write_text(t.replace("{{TABLE}}", short_blocks(main)).replace("{{READ}}", read), encoding="utf-8")
print("README written;", read)
