"""Draws how_many_waves_a_port_can_pass.png from out/ceiling.json: the share of light's line that the waves of a port take up.
Usage: oh_picture.py <out>      (needs matplotlib)"""
import json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, FULL, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#f3f3f1", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
table = json.load(open(os.path.join(HERE, "out", "ceiling.json")))["all steps weaker or stronger"]

fig, ax = plt.subplots(figsize=(8.2, 5.4), dpi=200)
ax.axhspan(100, 134, color=FULL, lw=0, zorder=0)
ax.axhline(100, color=INK, lw=1.2, zorder=2)
ax.text(.3, 128.5, "Here light's line is full. A port can pass no more waves than", color=SOFT, fontsize=9.6, va="center")
for s, color, width, words in (("1", INK, 2.4, "with steps between them\nas strong as in the trial"), (".25", BLUE, 2, "with steps a quarter\nas strong"), (".02", ORANGE, 2, "with steps a fiftieth\nas strong")):
    top, six = table[s]["waves a side at most"]["magnetic"], 100 * table[s]["taken up by six"]["magnetic"]
    slope = (100 - six) / (top - 6)
    ax.plot([1, top], [100 - slope * (top - 1), 100], color=color, lw=width, solid_capstyle="round", zorder=4)
    ax.plot([top], [100], "o", color=color, ms=7.5, mec="white", mew=1.4, zorder=5)
    ax.text(top, 117.5, "%d" % top, color=INK, fontsize=13, fontweight="bold", ha="center", va="center")
    ax.text(top, 108.4, words, color=INK, fontsize=8.8, ha="center", va="center", linespacing=1.25)
six = 100 * table["1"]["taken up by six"]["magnetic"]
ax.plot([6], [six], "o", color=INK, ms=9, mec="white", mew=1.6, zorder=6)
ax.annotate("the trial: six waves a side\ntake up %.0f per cent" % six, (6, six), (7.4, 28), color=INK, fontsize=9.8, va="center", linespacing=1.35, bbox={"facecolor": "white", "edgecolor": "none", "pad": 2.5},
            arrowprops={"arrowstyle": "-", "color": SOFT, "lw": .8, "shrinkB": 6})
ax.set_xlim(0, 19)
ax.set_ylim(0, 134)
ax.set_xticks([0, 5, 10, 15])
ax.set_yticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100 %"])
ax.grid(axis="y", color=GRID, lw=1, zorder=1)
ax.set_axisbelow(True)
ax.tick_params(length=0, colors=SOFT)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color("#bdbdbd")
ax.set_xlabel("waves side by side at each port, on each side of the boundary, for each kind of particle", color=SOFT, fontsize=9)
fig.text(.045, .945, "How many waves can a port pass before light's line is full?", color=INK, fontsize=13, fontweight="bold", va="center")
fig.text(.045, .897, "Share of the line's magnetic side, the one that fills up first. Voxels $5.5\\times10^{-31}$ m apart, three families, four ports.", color=SOFT, fontsize=9, va="center")
fig.subplots_adjust(left=.085, right=.975, top=.855, bottom=.115)
fig.savefig(sys.argv[1])
