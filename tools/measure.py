# Opens a Pine strategy in the Sidechair editor as a logged-out visitor (own incognito context on a Chromium that
# listens on a debugging port, set RD_CDP, e.g. http://127.0.0.1:9222) and prints what the Strategy Tester shows.
# Needs: pip install playwright. Usage: measure.py file.pine SYMBOL TF [shot.png]
import base64, sys, json, re
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
src = open(sys.argv[1], encoding="utf-8").read()
sym, tf = sys.argv[2], sys.argv[3]
shot = sys.argv[4] if len(sys.argv) > 4 else None
b64 = base64.urlsafe_b64encode(src.encode()).decode().rstrip("=")
url = f"https://sidechair.trading/pine?insert={b64}&symbol={sym}&tf={tf}"
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp(__import__("os").environ.get("RD_CDP", "http://127.0.0.1:9501"))
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.goto(url, wait_until="domcontentloaded", timeout=60000)
    text = ""
    for i in range(40):
        pg.wait_for_timeout(1500)
        text = pg.evaluate("() => document.body.innerText")
        if re.search(r"Net profit|Buy and hold|Total trades|No trades", text, re.I):
            pg.wait_for_timeout(2500)
            text = pg.evaluate("() => document.body.innerText")
            break
    if shot:
        pg.screenshot(path=shot)
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    i = next((k for k, l in enumerate(lines) if l == "Strategy Tester"), 0)
    print("URL len", len(url))
    print(" | ".join(lines[i:i + 60]))
    print("ERRS", errs[:3])
    ctx.close()
