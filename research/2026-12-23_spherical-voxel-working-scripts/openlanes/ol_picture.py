"""Draws waves_not_lines.png from out/chain_*.json, out/rows_*.json and out/window.json: left, how little of light's flow a full lane carries, by the number
of kinds of wave; right, how many waves a side give 1/137, equal top speeds and the electron's weight at once, by the strength of the steps.
Usage: ol_picture.py <out>      (needs matplotlib)"""
import glob, json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, FILL, BLUE, ORANGE, GRAY = "#191919", "#666666", "#e7e7e7", "#f1f1ee", "#257de0", "#f47230", "#9a9a9a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
get = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 5.9), dpi=200, gridspec_kw={"width_ratios": [1, 1.35]})
box = {"facecolor": "white", "edgecolor": "none", "pad": 1.5}

# left: the lines' own share of a flow that is led through, exact chain of four voxels
kinds = [2, 4, 6, 8, 12, 16, 20]
own = [100 * get(f"chain_exact_4_{f}_.3")["the lines' own share"] for f in kinds]
for y, (f, p) in enumerate(zip(kinds, own)):
    y = len(kinds) - 1 - y
    ax.barh(y, 100, height=.56, color=BLUE, zorder=2)
    ax.barh(y, p, height=.56, color=ORANGE, zorder=3)
    ax.plot([p, p], [y - .29, y + .29], color="white", lw=2, zorder=4)
    ax.text(-3, y, str(f), color=INK, fontsize=9.8, ha="right", va="center")
    ax.text(103, y, "%.0f %%" % p, color=INK, fontsize=9.8, ha="left", va="center")
ax.text(own[0] / 2, 6.55, "lines", color=INK, fontsize=9.4, ha="center", va="center")
ax.text((100 + own[0]) / 2, 6.55, "waves", color=INK, fontsize=9.4, ha="center", va="center")
ax.text(103, 6.55, "lines", color=SOFT, fontsize=9, ha="left", va="center")
ax.text(-3, 6.55, "kinds", color=SOFT, fontsize=9, ha="right", va="center")
ax.text(0, -.95, "The real medium has 24 kinds, and many waves of each.", color=SOFT, fontsize=9, ha="left", va="center")
ax.set_xlim(-16, 118)
ax.set_ylim(-1.35, 6.95)
ax.set_xticks([])
ax.set_yticks([])
ax.set_title("What carries light's flow when a lane is full with one line", color=INK, fontsize=10.6, loc="left", pad=8)

# right: waves a side against the strength of a step
S = [.003, .005, .01, .02, .05, .1, .25, .5, .75, 1., 2.]
N = [np.mean(list(get("rows_%s_wound" % (("%g" % s).lstrip("0") if s < 1 else "%g" % s))["found"]["waves a side"].values())) for s in S]
window = get("window")["from here on"]
hold, free = window["light's line holds, by the mark"]["step"], window["every half has its full loss untrimmed"]
bx.axvspan(.0022, hold, color=FILL, lw=0, zorder=0)
bx.plot([free["step"]] * 2, [0, 35.5], color=GRAY, lw=1.2, ls=(0, (4, 3)), zorder=1)
bx.plot(S, N, color=BLUE, lw=2.4, zorder=4, solid_capstyle="round")
bx.scatter(S, N, s=46, color=BLUE, edgecolor="white", linewidth=1.4, zorder=5)
bx.plot([.0022, 2.6], [6, 6], color=INK, lw=1.1, zorder=2)
bx.text(.0025, 7.15, "the trial's six", color=INK, fontsize=9.2, ha="left", va="center", zorder=6)
for s, dx, dy in ((.02, 0, -2.2), (.25, 0, 2.2), (1., .17, -1.1), (2., -.2, 1.2)):
    n = N[S.index(s)]
    bx.text(s + dx * s, n + dy, "%.0f" % n, color=INK, fontsize=9.8, ha="center", va="center", zorder=6)
bx.text(.0175, 23.5, "Too few waves:\nlight's line would\njitter itself apart", color=SOFT, fontsize=9.2, ha="center", va="center", linespacing=1.4)
bx.text(.312, 23.5, "The forces' jitter\nunhooks some\nhalves, unless\ntrimmed", color=SOFT, fontsize=9.2, ha="center", va="center", linespacing=1.4, zorder=3)
bx.text(1.45, 9.6, "Holds by itself,\nfrom %.0f waves" % free["waves a side"], color=INK, fontsize=9.4, ha="center", va="center", linespacing=1.4, bbox=box, zorder=3)
bx.set_xscale("log")
bx.set_xlim(.0022, 2.7)
bx.set_ylim(0, 35.5)
bx.set_xticks([.003, .01, .03, .1, .3, 1, 2], ["0.003", "0.01", "0.03", "0.1", "0.3", "1", "2"])
bx.minorticks_off()
bx.set_yticks([0, 10, 20, 30])
bx.grid(axis="y", color=GRID, lw=1, zorder=0)
bx.set_xlabel("strength of a step along the row, in hops from voxel to voxel", color=SOFT, fontsize=9)
bx.set_title("Waves of each kind on each side of a port that give 1/137\nand the electron's weight at once", color=INK, fontsize=10.6, loc="left", pad=8, linespacing=1.35)

for a in (ax, bx):
    a.set_axisbelow(True)
    a.tick_params(length=0, colors=SOFT)
    for side in ("top", "right", "left", "bottom"):
        a.spines[side].set_visible(False)
fig.text(.03, .955, "One line to a lane is enough for light, if many waves use it", color=INK, fontsize=13.4, fontweight="bold", va="center")
fig.text(.03, .912, "Left: an exact chain of four voxels with a flow led through. Right: voxels $3.5\\times10^{-29}$ m apart, light's line made of nothing but the waves.", color=SOFT, fontsize=9, va="center")
fig.subplots_adjust(left=.03, right=.985, top=.8, bottom=.115, wspace=.09)
fig.savefig(sys.argv[1])
