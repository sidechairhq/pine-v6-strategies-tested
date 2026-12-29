# runs each pine file in the Sidechair editor as a logged-out visitor (tools/measure.py) and saves the tester text to results/raw
import subprocess, sys, pathlib, os, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
MEASURE = str(ROOT.parent / "tools" / "measure.py")
RAW = ROOT / "results" / "raw"; RAW.mkdir(parents=True, exist_ok=True)
def run(pine, sym, tf, tag, tries=3):
    out = RAW / f"{tag}.txt"
    if out.exists() and "Net profit" in out.read_text(encoding="utf-8") or (out.exists() and "No trades" in out.read_text(encoding="utf-8")):
        return out.read_text(encoding="utf-8")
    for k in range(tries):
        r = subprocess.run([sys.executable, MEASURE, str(pine), sym, tf], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8":"1"})
        txt = r.stdout + (r.stderr[-300:] if r.returncode else "")
        if "Total trades" in txt or "No trades" in txt:
            out.write_text(txt, encoding="utf-8"); return txt
    out.with_suffix(".fail.txt").write_text(txt, encoding="utf-8"); return txt
if __name__ == "__main__":
    print(run(*sys.argv[1:5])[:1500])
