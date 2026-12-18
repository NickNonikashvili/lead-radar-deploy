"""Charts of the v0.6 simulator results: results/timeline.png, results/rebirths.png, results/level_income.png

    python3 6_Simulator/make_charts_v06.py      (after simulate_v06.py)
"""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(HERE, "results")
S = json.load(open(os.path.join(RES, "summary.json")))
D5 = json.load(open(os.path.join(os.path.dirname(ROOT), "Big_Update_v0.5", "1_Data", "update_v05.json")))
D6 = json.load(open(os.path.join(ROOT, "1_Config", "update_v06.json")))

plt.rcParams["font.family"] = "DejaVu Sans"
TEXT, TEXT2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
SERIES = {"typical": "#257de0", "payer": "#f47230", "casual": "#00b894"}   # categorical slots 1-3 (validated in v0.5)
plt.rcParams.update({"axes.edgecolor": GRID, "axes.labelcolor": TEXT2, "xtick.color": TEXT2, "ytick.color": TEXT2,
                     "font.size": 11, "axes.titlesize": 14, "axes.titleweight": "bold"})
TIERS = [t["name"] for t in D5["tiers"]]
SHOWN = [t["shown"] if t["name"] != "Glitched" else "?@$73.gndkx!" for t in D5["tiers"]]
XMAX = 1600
NRUNS = len(S["typical"]["hatches"])


def style(ax):
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def hours_ticks(ax, axis="x"):
    ticks = [1 / 60, 10 / 60, 1, 3, 10, 30, 100, 300, 1000]
    labels = ["1 min", "10 min", "1 h", "3 h", "10 h", "30 h", "100 h", "300 h", "1000 h"]
    (ax.set_xticks if axis == "x" else ax.set_yticks)(ticks)
    (ax.set_xticklabels if axis == "x" else ax.set_yticklabels)(labels)


# ------------------------------------------------------------------ 1. rarest tier over time
fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
fig.patch.set_facecolor(SURF)
style(ax)
for prof, col in SERIES.items():
    med = S[prof]["median"]
    pts = [(1 / 120, 0)] + [(med["tier:" + t] / 3600, i) for i, t in enumerate(TIERS) if i and med.get("tier:" + t)]
    xs, ys = zip(*pts)
    xs, ys = list(xs) + [XMAX], list(ys) + [ys[-1]]
    ax.step(xs, ys, where="post", color=col, linewidth=2, label=prof)
    ax.plot(xs[1:-1], ys[1:-1], "o", color=col, markersize=7, markeredgecolor=SURF, markeredgewidth=2)
    ax.annotate(prof, (XMAX, ys[-1]), xytext=(6, {"typical": 9, "payer": -2, "casual": -13}[prof]),
                textcoords="offset points", color=TEXT, fontsize=11, va="center")
ax.set_xscale("log")
ax.set_xlim(1 / 120, XMAX)
hours_ticks(ax)
ax.set_yticks(range(len(TIERS)))
ax.set_yticklabels(SHOWN)
ax.set_ylim(-0.5, len(TIERS) - 0.4)
ax.set_xlabel("hours played (log scale)")
ax.set_title("v0.6, no Splicer: rarest tier owned over time (median of %d players per profile)" % NRUNS,
             loc="left", color=TEXT)
ax.legend(loc="upper left", frameon=False, labelcolor=TEXT)
fig.tight_layout()
fig.subplots_adjust(right=0.92)
fig.savefig(os.path.join(RES, "timeline.png"), facecolor=SURF)
plt.close(fig)

# ------------------------------------------------------------------ 2. rebirths
fig, ax = plt.subplots(figsize=(11, 5.6), dpi=160)
fig.patch.set_facecolor(SURF)
style(ax)
for prof, col in SERIES.items():
    med = S[prof]["median"]
    pts = [(r, med.get("rebirth:%d" % r) / 3600) for r in range(1, 21) if med.get("rebirth:%d" % r)]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, "-o", color=col, linewidth=2, markersize=7, markeredgecolor=SURF, markeredgewidth=2, label=prof)
    ax.annotate(prof, (xs[-1], ys[-1]), xytext=(8, {"typical": 0, "payer": -10, "casual": 6}[prof]),
                textcoords="offset points", color=TEXT, va="center")
ax.set_yscale("log")
hours_ticks(ax, "y")
ax.set_ylim(3, XMAX)
ax.set_xticks(range(1, 21))
ax.set_xlim(0.5, 20.8)
ax.axvline(10.5, color=TEXT2, linewidth=1, linestyle=(0, (4, 3)))
ax.text(10.6, 4, "after Rebirth 10: max level +17 each,\nup to 300 at Rebirth 20", color=TEXT2, fontsize=10)
ax.text(1, 1300, "typical and payer nearly overlap: later rebirths wait on level, not Biomass", color=TEXT2, fontsize=10)
ax.set_xlabel("rebirth")
ax.set_ylabel("hours played when reached (log scale)")
ax.set_title("When each rebirth is reached (doors lock again at every rebirth)", loc="left", color=TEXT)
ax.legend(loc="center left", bbox_to_anchor=(0, 0.72), frameon=False, labelcolor=TEXT)
fig.tight_layout()
fig.savefig(os.path.join(RES, "rebirths.png"), facecolor=SURF)
plt.close(fig)

# ------------------------------------------------------------------ 3. level and income of one typical player
tr = S["typical"]["track"]
hrs = [p[0] / 3600 for p in tr]
fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 7.4), dpi=160, sharex=True, gridspec_kw={"height_ratios": [1.15, 1]})
fig.patch.set_facecolor(SURF)
for a in (a1, a2):
    style(a)
bands = [("Frozen Wild", 55, 105, "#DCEBFA"), ("Abyss Wild", 110, 300, "#D9F2EC")]
for nm, lo, hi, c in bands:
    a1.axhspan(lo, hi, color=c, zorder=0)
    a1.text(1.2, (lo + hi) / 2, nm, color=TEXT2, fontsize=10, va="center")
a1.plot(hrs, [p[2] for p in tr], color=SERIES["typical"], linewidth=1.4)
for key, lab in (("portal:FrozenWild", "Frozen portal"), ("portal:AbyssWild", "Abyss portal"),
                 ("upgrader:first", "Upgrader (Lv 50)"), ("level:300", "Level 300")):
    t = S["typical"]["median"].get(key)
    if t:
        a1.axvline(t / 3600, color=TEXT2, linewidth=1, linestyle=(0, (4, 3)))
        a1.text(t / 3600 * 1.04, 286 if key != "level:300" else 250, lab, color=TEXT, fontsize=9.5, rotation=90, va="top")
a1.set_ylim(0, 310)
a1.set_ylabel("level (drops at each rebirth)")
a1.set_title("One typical player: level and income over 1,600 hours", loc="left", color=TEXT)
a2.plot(hrs, [max(p[1], 1) for p in tr], color=SERIES["typical"], linewidth=1.4)
a2.set_yscale("log")
a2.set_ylabel("Biomass per second (log)")
a2.set_xscale("log")
a2.set_xlim(1, XMAX)
hours_ticks(a2)
a2.set_xlim(1, XMAX)
a2.set_xlabel("hours played (log scale)")
fig.tight_layout()
fig.savefig(os.path.join(RES, "level_income.png"), facecolor=SURF)
plt.close(fig)
print("charts written to", RES)
