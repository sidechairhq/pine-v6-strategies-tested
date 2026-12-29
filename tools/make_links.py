# Writes run_in_sidechair.md: one row per strategy, one open-in-chart link per tested market.
# Slugs come from results/links/*.paste.txt (the share links made on sidechair.trading/pine/paste).
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
res = json.loads((root / "results" / "results.json").read_text(encoding="utf-8"))
NAMES = {"01-opening-range-breakout": "Opening range breakout", "02-ema-cross": "EMA cross", "03-rsi2-mean-reversion": "RSI(2) mean reversion",
         "04-donchian-breakout": "Donchian breakout", "05-bollinger-reversion": "Bollinger reversion", "06-atr-trailing-trend": "ATR trailing trend",
         "07-vwap-reversion": "VWAP reversion"}
TAG = "gh-pine-v6-strategies-tested"
slugs = {}
for f in (root / "results" / "links").glob("*.paste.txt"):
    slugs[f.name.replace(".paste.txt", "")] = re.search(r'"slug": "(\w+)"', f.read_text(encoding="utf-8"))[1]
L = ["# Run them in Sidechair", "",
     "Each link opens the script on the market it was measured on, in the free editor, no account. Click **Add to chart** once and the Strategy Tester fills in.",
     "The window is whatever the engine holds when you open it, so your numbers will differ from [RESULTS.md](RESULTS.md) a little (daily) or a lot (5-minute and 15-minute).", "",
     "| Strategy | Markets |", "|---|---|"]
for f, name in NAMES.items():
    cells = []
    for r in sorted((x for x in res if x["file"] == f), key=lambda x: x["asked_symbol"] != "SPY"):
        cells.append(f"[{r['asked_symbol']} {r['tf']}](https://sidechair.trading/pine?shared={slugs[f]}&symbol={r['asked_symbol']}&tf={r['tf']}&ref={TAG})")
    L.append(f"| {name} | {' / '.join(cells)} |")
L += ["", "To try another market, change the symbol in the editor after it opens.", ""]
(root / "run_in_sidechair.md").write_text("\n".join(L), encoding="utf-8")
print("\n".join(L[:12]))
