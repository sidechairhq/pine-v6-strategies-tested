# builds windowed copies of the repo strategies: entries only inside [from, to), an open trade is closed when the window ends
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = ROOT.parent / "strategies"
OUT = ROOT / "pine"
EDITS = {
 "02-ema-cross": [("if ta.crossover(fast, slow)", "up = ta.crossover(fast, slow)\ndn = ta.crossunder(fast, slow)\n\nif inWin and up"),
                  ("if ta.crossunder(fast, slow)", "if inWin and dn")],
 "03-rsi2-mean-reversion": [("if rsi < dipLevel and close > trend and strategy.position_size == 0", "if inWin and rsi < dipLevel and close > trend and strategy.position_size == 0")],
 "04-donchian-breakout": [("if close > upperEntry", "if inWin and close > upperEntry"), ("if close < lowerEntry", "if inWin and close < lowerEntry")],
 "05-bollinger-reversion": [("if close < lower and strategy.position_size == 0", "if inWin and close < lower and strategy.position_size == 0"),
                            ("if close > upper and strategy.position_size == 0", "if inWin and close > upper and strategy.position_size == 0")],
 "06-atr-trailing-trend": [("if close > hh and close > trend", "if inWin and close > hh and close > trend"),
                           ("else if close < ll and close < trend", "else if inWin and close < ll and close < trend")],
}
def window_block(f, t):
    fy, fm, fd = f; ty, tm, td = t
    return ("\n// Window: new entries only while FROM <= bar time < TO; an open trade is closed when the window ends.\n"
            f"fromT = timestamp(\"UTC\", {fy}, {fm}, {fd}, 0, 0)\n"
            f"toT   = timestamp(\"UTC\", {ty}, {tm}, {td}, 0, 0)\n"
            "inWin = time >= fromT and time < toT\n"
            "if time >= toT\n    strategy.close_all()\n")
def build(name, f, t, params=None):
    src = (REPO / f"{name}.pine").read_text(encoding="utf-8")
    for a, b in EDITS[name]:
        assert a in src, (name, a)
        src = src.replace(a, b)
    if params:
        for k, v in params.items():
            src, n = re.subn(rf"^({k}\s*=\s*input\.(?:int|float)\()[0-9.]+", rf"\g<1>{v}", src, flags=re.M)
            assert n == 1, (k, n)
    # insert window block after the strategy(...) declaration (ends at the first blank line)
    i = src.index("\n\n")
    return src[:i] + "\n" + window_block(f, t) + src[i:]
def bh(f, t):
    return ("//@version=6\n"
            "strategy(\"Buy and hold over a window\", overlay = true, initial_capital = 50000,\n"
            "     default_qty_type = strategy.percent_of_equity, default_qty_value = 100,\n"
            "     commission_type = strategy.commission.percent, commission_value = 0, slippage = 0)\n"
            + window_block(f, t) +
            "\nif inWin and strategy.position_size == 0\n    strategy.entry(\"Long\", strategy.long)\n")
