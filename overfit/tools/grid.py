import gen, runall, pathlib, itertools
P = pathlib.Path(__file__).resolve().parent.parent / "pine"
SPLIT = (2024,7,1)
for fast, slow in itertools.product([5,10,20,30],[50,100,200]):
    for per, (f, t) in {"fit": ((2000,1,1), SPLIT), "held": (SPLIT, (2035,1,1))}.items():
        tag = f"grid-ema__SPY__1h__f{fast}s{slow}__{per}"
        p = P / f"{tag}.pine"; p.write_text(gen.build("02-ema-cross", f, t, {"fastLen": fast, "slowLen": slow}), encoding="utf-8")
        runall.run(p, "SPY", "1h", tag); print("done", tag, flush=True)
