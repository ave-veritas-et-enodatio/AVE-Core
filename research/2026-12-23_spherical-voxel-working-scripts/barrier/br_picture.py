"""Draws one_barrier_for_all.png from out/jitter_*.json and out/mix_same_7.json: left, what the trembling of the known forces leaves of a barrier, by its
sort; right, the nine isolations against what one and the same thickness gives by chance.      Usage: br_picture.py <out>      (needs matplotlib)"""
import json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, FILL, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#d9d9d4", "#257de0", "#f47230", "#00b894"
DB = 8.685889638
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
get = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.8, 6.1), dpi=200, gridspec_kw={"width_ratios": [1, 1.12]})

# left: per cent of the still barrier's isolation, mean and range of twelve draws
SORTS = (("ports_2.556_14", BLUE, "o", "even, through the ports"), ("plain_2.447_14", AQUA, "s", "even, inside the voxel"), ("wound_2.05_16", ORANGE, "D", "twisted, inside the voxel"))
KINDS = ("right electron", "left electron", "right down", "right up", "left quark")
for i, (f, color, mark, name) in enumerate(SORTS):
    o = get("jitter_" + f)
    for j, k in enumerate(KINDS):
        x, y = [100 * v / o["loss, still"] for v in o[k]["loss left"]], len(KINDS) - 1 - j + .22 * (1 - i)
        ax.plot([min(x), max(x)], [y, y], color=color, lw=2, solid_capstyle="round", zorder=3)
        ax.scatter([sum(x) / len(x)], [y], s=62, color=color, marker=mark, edgecolor="white", linewidth=1.4, zorder=4)
    ax.scatter([6], [5.62 - .3 * i], s=62, color=color, marker=mark, edgecolor="white", linewidth=1.4, zorder=4, clip_on=False)
    ax.text(10, 5.62 - .3 * i, name, color=INK, fontsize=9.4, ha="left", va="center")
ax.plot([100, 100], [-.5, 4.55], color=INK, lw=1.1, zorder=2)
ax.text(100, 4.68, "what it isolates\nstanding still", color=SOFT, fontsize=9, ha="center", va="bottom", linespacing=1.35)
for j, k in enumerate(KINDS):
    ax.text(-4, len(KINDS) - 1 - j, k, color=INK, fontsize=9.8, ha="right", va="center")
ax.set_xlim(-44, 146)
ax.set_ylim(-.6, 5.85)
ax.set_xticks([0, 50, 100], ["0", "50", "100 %"])
ax.set_xlabel("isolation left, share of that of the still barrier, in dB", color=SOFT, fontsize=9)
ax.xaxis.set_label_coords(.62, -.065)
ax.set_title("What the vacuum's trembling leaves of a barrier", color=INK, fontsize=10.8, loc="left", pad=8)

# right: nine weights, one thickness
o = get("mix_same_7")
b, nature = o["QUE"]["best"], o["nature, logarithms"]
WHO = (("electron", 6), ("up quark", 0), ("down quark", 3), ("strange quark", 4), ("muon", 7), ("charm quark", 1), ("bottom quark", 5), ("tau", 8), ("top quark", 2))
for j, (name, i) in enumerate(WHO):
    y, m, s, x = len(WHO) - 1 - j, -DB * b["middle of the draws"][i], DB * b["spread of the draws"][i], -DB * nature[i]
    bx.barh(y, 2 * s, left=m - s, height=.5, color=FILL, zorder=2)
    bx.plot([m, m], [y - .25, y + .25], color="white", lw=2, zorder=3)
    bx.scatter([x], [y], s=66, color=INK, edgecolor="white", linewidth=1.4, zorder=5)
    bx.text(-5, y, name, color=INK, fontsize=9.8, ha="right", va="center")
    bx.text(x, y + .37, "%.0f" % x, color=INK, fontsize=8.8, ha="center", va="center", zorder=6)
bx.scatter([91], [1.25], s=66, color=INK, edgecolor="white", linewidth=1.4, zorder=5)
bx.text(96, 1.25, "measured", color=INK, fontsize=9.4, ha="left", va="center")
bx.barh(.65, 9, left=86.5, height=.34, color=FILL, zorder=2)
bx.text(98.5, .65, "one barrier for all,\ntwo thirds of chance draws", color=INK, fontsize=9.4, ha="left", va="center", linespacing=1.35)
bx.set_xlim(-46, 172)
bx.set_ylim(-.6, 8.75)
bx.set_xticks([0, 50, 100, 150], ["0", "50", "100", "150 dB"])
bx.set_xlabel("isolation between the two halves, below the coat's 174 GeV", color=SOFT, fontsize=9)
bx.xaxis.set_label_coords(.6, -.065)
bx.set_title("One thickness for all nine weights, two numbers put in", color=INK, fontsize=10.8, loc="left", pad=8)

for a in (ax, bx):
    a.grid(axis="x", color=GRID, lw=1, zorder=0)
    a.set_axisbelow(True)
    a.set_yticks([])
    a.tick_params(length=0, colors=SOFT)
    for side in ("top", "right", "left", "bottom"):
        a.spines[side].set_visible(False)
fig.text(.02, .957, "One barrier could serve electron, muon, tau and quarks, if it is an even one", color=INK, fontsize=13.6, fontweight="bold", va="center")
fig.text(.02, .915, "On paper. Left: means and ranges of 12 chance draws on 54 voxels. Right: the three families mix at each step for left quark, right up and right electron.", color=SOFT, fontsize=9, va="center")
fig.subplots_adjust(left=.02, right=.985, top=.815, bottom=.115, wspace=.05)
fig.savefig(sys.argv[1])
