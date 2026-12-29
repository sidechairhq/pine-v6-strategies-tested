# Draws assets/results-card.png (1600x900) from results/results.json. Needs a Chromium with a debugging port in RD_CDP and the Geist font file.
# Usage: python make_card.py <path to Geist-Variable.ttf>
import base64, json, os, pathlib, sys, tempfile
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
res = json.loads((root / "results" / "results.json").read_text(encoding="utf-8"))
font = base64.b64encode(pathlib.Path(sys.argv[1]).read_bytes()).decode()
NAMES = [("01-opening-range-breakout", "Opening range breakout"), ("02-ema-cross", "EMA cross"), ("03-rsi2-mean-reversion", "RSI(2) mean reversion"),
         ("04-donchian-breakout", "Donchian breakout"), ("05-bollinger-reversion", "Bollinger reversion"), ("06-atr-trailing-trend", "ATR trailing trend"),
         ("07-vwap-reversion", "VWAP reversion")]
def fmt(x): return ("+" if x > 0 else "-" if x < 0 else "") + f"{abs(x):.1f}%"
MAXV = max(abs(r["net_pct"]) for r in res)
def cell(r):
    c = "#7fcaff" if r["net_pct"] >= 0 else "#ff9cbc"
    w = abs(r["net_pct"]) / MAXV * 100
    return (f'<div class="cell"><div class="top"><span class="mk">{r["asked_symbol"]} {r["tf"]}</span><span class="v" style="color:{c}">{fmt(r["net_pct"])}</span></div>'
            f'<div class="bar"><i style="width:{w:.1f}%;background:{c}"></i></div>'
            f'<div class="sub">{r["trades"]} trades · max drawdown {r["dd_pct"]:.1f}%</div></div>')
rows = ""
for f, name in NAMES:
    rs = sorted((r for r in res if r["file"] == f), key=lambda r: r["asked_symbol"] != "SPY")
    rows += f'<div class="row"><div class="nm">{name}</div>{cell(rs[0])}{cell(rs[1])}</div>'
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:G;src:url(data:font/ttf;base64,{font});font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}
body{{width:1600px;height:900px;background:#000;color:#f7f7f7;font-family:G;font-weight:400;padding:48px 88px 0}}
h1{{font-weight:500;font-size:54px;letter-spacing:-.01em;line-height:1}}
.lead{{font-size:25px;color:#a6a6a6;margin-top:12px}}
.head,.row{{display:grid;grid-template-columns:400px 1fr 1fr;column-gap:56px}}
.head{{margin-top:24px;font-size:20px;color:#8a8a8a;padding-bottom:10px;border-bottom:1px solid #2a2a2a}}
.row{{align-items:center;height:84px;border-bottom:1px solid #1c1c1c}}
.nm{{font-size:30px;font-weight:500}}
.top{{display:flex;justify-content:space-between;align-items:baseline;line-height:36px}}
.mk{{font-size:22px;color:#a6a6a6}}
.v{{font-size:32px;font-weight:500}}
.bar{{height:6px;background:#161616;margin:5px 0 5px;border-radius:3px}}
.bar i{{display:block;height:6px;border-radius:3px}}
.sub{{font-size:20px;line-height:22px;color:#8a8a8a}}
.foot{{position:absolute;left:88px;bottom:28px;font-size:20px;color:#8a8a8a}}
</style>
<h1>7 Pine v6 strategies, measured</h1>
<div class="lead">14 runs on the Sidechair engine, every one shown. Net profit, window ends Dec 29, 2026.</div>
<div class="head"><div>Strategy</div><div>First market</div><div>Second market</div></div>
{rows}
<div class="foot">0.05% commission and 2 ticks slippage per order. Examples to learn from, not advice.</div>"""
tmp = pathlib.Path(tempfile.gettempdir()) / "pine-v6-card.html"
tmp.write_text(html, encoding="utf-8")
(root / "assets").mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp(os.environ.get("RD_CDP", "http://127.0.0.1:9501"))
    ctx = b.new_context(viewport={"width": 1600, "height": 900})
    pg = ctx.new_page()
    pg.goto(tmp.as_uri()); pg.wait_for_timeout(800)
    print("scroll", pg.evaluate("() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]"))
    pg.screenshot(path=str(root / "assets" / "results-card.png"))
    ctx.close()
