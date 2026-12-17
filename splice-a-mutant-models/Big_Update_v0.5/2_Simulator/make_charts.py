"""Charts of the simulator results: results/timeline.png and results/rebirths.png

    python3 make_charts.py      (after simulate.py)
"""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
S = json.load(open(os.path.join(RES, "summary.json")))
DATA = json.load(open(os.path.join(os.path.dirname(HERE), "1_Data", "update_v05.json")))

plt.rcParams["font.family"] = "DejaVu Sans"   # Nunito ships as a variable font, which matplotlib reads at its thinnest weight
TEXT, TEXT2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
SERIES = {"typical": "#257de0", "payer": "#f47230", "casual": "#00b894"}   # categorical slots 1-3
plt.rcParams.update({"axes.edgecolor": GRID, "axes.labelcolor": TEXT2, "xtick.color": TEXT2, "ytick.color": TEXT2,
                     "font.size": 11, "axes.titlesize": 14, "axes.titleweight": "bold"})

TIERS = [t["name"] for t in DATA["tiers"]]
SHOWN = [t["shown"] if t["name"] != "Glitched" else "?@$73.gndkx!" for t in DATA["tiers"]]
TARGET_H = {"Epic": 10 / 60, "Legendary": 1, "Mythic": 3, "Chromatic": 8, "Divine": 16, "Celestial": 28,
            "Cosmic": 60, "Eternal": 140, "Glitched": 450}


def style(ax):
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def hours_ticks(ax, axis="x"):
    ticks = [1 / 60, 10 / 60, 1, 3, 10, 30, 100, 300, 800]
    labels = ["1 min", "10 min", "1 h", "3 h", "10 h", "30 h", "100 h", "300 h", "800 h"]
    (ax.set_xticks if axis == "x" else ax.set_yticks)(ticks)
    (ax.set_xticklabels if axis == "x" else ax.set_yticklabels)(labels)


# ------------------------------------------------------------------ 1. tiers over time
fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
fig.patch.set_facecolor(SURF)
style(ax)
for prof, col in SERIES.items():
    med = S[prof]["median"]
    pts = [(1 / 120, 0)] + [(med["tier:" + t] / 3600, i) for i, t in enumerate(TIERS) if i and med.get("tier:" + t)]
    xs, ys = zip(*pts)
    xs = list(xs) + [800]
    ys = list(ys) + [ys[-1]]
    ax.step(xs, ys, where="post", color=col, linewidth=2, label=prof)
    ax.plot(xs[1:-1], ys[1:-1], "o", color=col, markersize=7, markeredgecolor=SURF, markeredgewidth=2)
    ax.annotate(prof, (800, ys[-1]), xytext=(6, {"typical": 9, "payer": -2, "casual": -13}[prof]),
                textcoords="offset points", color=TEXT, fontsize=11, va="center")
tx = [(TARGET_H[t], TIERS.index(t)) for t in TARGET_H]
ax.plot([x for x, _ in tx], [y for _, y in tx], "D", markersize=8, markerfacecolor="none", markeredgecolor=TEXT2,
        markeredgewidth=1.5, label="target (typical)")
ax.set_xscale("log")
ax.set_xlim(1 / 120, 800)
hours_ticks(ax)
ax.set_yticks(range(len(TIERS)))
ax.set_yticklabels(SHOWN)
ax.set_ylim(-0.5, len(TIERS) - 0.4)
ax.set_xlabel("hours played (log scale)")
ax.set_title("Rarest tier owned over time (median of 3 simulated players per profile)", loc="left", color=TEXT)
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
    if not pts:
        continue
    xs, ys = zip(*pts)
    ax.plot(xs, ys, "-o", color=col, linewidth=2, markersize=7, markeredgecolor=SURF, markeredgewidth=2, label=prof)
    ax.annotate(prof, (xs[-1], ys[-1]), xytext=(8, {"typical": 0, "payer": -10, "casual": 6}[prof]),
                textcoords="offset points", color=TEXT, va="center")
ax.set_yscale("log")
hours_ticks(ax, "y")
ax.set_ylim(2, 900)
ax.set_xticks(range(1, 21))
ax.set_xlim(0.5, 20.5)
ax.set_xlabel("rebirth")
ax.set_ylabel("hours played when reached (log scale)")
ax.set_title("When each rebirth is reached: every gap is longer than the last", loc="left", color=TEXT)
ax.legend(loc="upper left", frameon=False, labelcolor=TEXT)
fig.tight_layout()
fig.savefig(os.path.join(RES, "rebirths.png"), facecolor=SURF)
plt.close(fig)
print("charts written to", RES)
