"""Change 1 "hours printout": total XP and simulated hours to reach levels 10 ... 300.

    python3 6_Simulator/hours_printout_v06.py     (after simulate_v06.py)  ->  results/hours_printout.md

Hours are the median first time each profile reaches the level (the simulator plays 1,600 hours with rebirths,
so "first reach" of level 150 happens after Rebirth 11 has raised the cap to 147+).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S = json.load(open(os.path.join(HERE, "results", "summary.json")))
D6 = json.load(open(os.path.join(ROOT, "1_Config", "update_v06.json")))
X = {int(k): v for k, v in D6["levels"]["xp_to_next"].items()}
CAP = D6["levels"]["max_level_by_rebirth"]


def short(n):
    for v, s in ((1e15, "Qa"), (1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if n >= v:
            return ("%.3g" % (n / v)) + s
    return "%d" % n


def hours(t):
    if t is None:
        return "-"
    h = t / 3600
    return "%d min" % round(h * 60) if h < 1 else ("%.1f h" % h if h < 100 else "%d h" % round(h))


def first_reach(track, lv):
    return next((p[0] for p in track if p[2] >= lv), None)


rows = []
cum = 0
need = {}
for L in range(1, 300):
    cum += X[L]
    need[L + 1] = cum
levels = [10, 30, 50, 100, 150, 200, 250, 300]   # the levels the simulator logs (spec asks for 50 ... 300)
out = ["# Hours printout (Change 1)", "",
       "XP per level: v0.5 curve up to level %d, then `X(L) = X(%d) x %s^(L - %d)`. A player's level resets at each rebirth, "
       "so the XP column is XP from level 1 in one go; the hours are real play time including all rebirths before it." % (
           D6["levels"]["xp_keep_upto"], D6["levels"]["xp_keep_upto"], D6["levels"]["xp_growth_above"],
           D6["levels"]["xp_keep_upto"]), "",
       "| Level | XP for this level | Total XP from level 1 | Rebirths needed | typical | payer | casual |",
       "|---|---|---|---|---|---|---|"]
for L in levels:
    rb = next(i for i, c in enumerate(CAP) if c >= L)
    cells = []
    for prof in ("typical", "payer", "casual"):
        med = S[prof]["median"].get("level:%d" % L)
        reached = S[prof]["reached"].get("level:%d" % L, "")
        cells.append(hours(med) if med is not None and not reached.startswith("0/") else "not in 1,600 h")
    out.append("| %d | %s | %s | %d | %s |" % (L, short(X.get(L - 1, 0)), short(need.get(L, 0)), rb, " | ".join(cells)))
out += ["", "Medians of %d simulated players per profile. "
        "To tune: change `XP_G` in tools/data_v06.py, run it, then the simulator and this script." % len(S["typical"]["hatches"])]
open(os.path.join(HERE, "results", "hours_printout.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
