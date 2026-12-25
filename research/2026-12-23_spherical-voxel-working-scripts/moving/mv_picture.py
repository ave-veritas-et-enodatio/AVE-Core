"""One picture from out/wall.json and out/ring.json: the hump that holds a closing wall open, and when a pattern that does not last lets an electron by."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.edgecolor": GRID, "axes.linewidth": 1})
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.9), dpi=200)
fig.subplots_adjust(left=0.06, right=0.985, top=0.76, bottom=0.13, wspace=0.2)
for ax in (a, b):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)

walls = json.load(open(os.path.join(OUT, "wall.json")))["walls"]
tops = [g["hump"]["height"] for g in walls]
mid = int(np.argsort(tops)[len(tops) // 2])
for k, g in enumerate(walls):
    w = np.array([p["width"] for p in g["line"]])
    e = np.array([p["whole"] for p in g["line"]])
    if k != mid:
        a.plot(w, e, color=BLUE, lw=1, alpha=0.25)
w = np.array([p["width"] for p in walls[mid]["line"]])
e = np.array([p["whole"] for p in walls[mid]["line"]])
p = np.array([q["plain"] for q in walls[mid]["line"]])
a.plot(w, p, color=ORANGE, lw=2)
a.plot(w, e, color=BLUE, lw=2.6)
a.set_xscale("log")
a.set_xlim(1.2e-3, 0.6)
a.set_ylim(0, 23.5)
a.set_yticks([0, 5, 10, 15, 20])
a.set_xticks([0.002, 0.01, 0.05, 0.2, 0.5])
a.set_xticklabels(["0.002", "0.01", "0.05", "0.2", "0.5"])
a.minorticks_off()
a.set_xlabel("width of the wall, in spacings (it closes to the left)")
a.text(0.0, 1.17, "A wall that closes is held open, up to a hump", transform=a.transAxes, fontsize=11.5, fontweight="bold")
a.text(0.0, 1.055, "Noise of light on one wall between two bubbles, in beats.\nThin lines: 35 walls. Thick: the middle one of them", transform=a.transAxes, color=SOFT, fontsize=9)
a.text(0.122, 17.2, "if a contact could\nhold a part of a line", color=INK, fontsize=9)
a.plot([0.103], [17.75], marker="s", ms=7, color=ORANGE, clip_on=False)
a.text(0.0019, 6.6, "lines come whole:\nthe push ends", color=INK, fontsize=9)
a.plot([0.0016], [7.15], marker="s", ms=7, color=BLUE, clip_on=False)

ring = json.load(open(os.path.join(OUT, "ring.json")))["trembling"]
x = np.array([r["over_quantum"] for row in ring for r in row["runs"] if r["m"] > 0])
y = np.array([r["in_one_level"] for row in ring for r in row["runs"] if r["m"] > 0])
b.axvspan(1.2e-2, 1, color=BLUE, alpha=0.07, lw=0)
b.axvline(1, color=SOFT, lw=1.5, ls=(0, (6, 4)))
b.plot(x, y, "o", ms=8, color=BLUE, mec="white", mew=1.5, clip_on=False, zorder=3)
b.set_xscale("log")
b.set_xlim(1.2e-2, 150)
b.set_ylim(0, 1.03)
b.set_yticks([0, 0.25, 0.5, 0.75, 1])
b.set_yticklabels(["0", "25%", "50%", "75%", "100%"])
b.set_xticks([0.1, 1, 10, 100])
b.set_xticklabels(["0.1", "1", "10", "100"])
b.minorticks_off()
b.set_xlabel("the electron's energy over the quantum of one swap")
b.text(0.0, 1.17, "A pattern that does not last lets the electron by", transform=b.transAxes, fontsize=11.5, fontweight="bold")
b.text(0.0, 1.055, "Share of the electron that stays in one level, on a ring of ten places whose\nswaps tremble. Each dot: one run at one quantum, worked exactly", transform=b.transAxes, color=SOFT, fontsize=9)
b.text(0.0145, 0.86, "it runs clear", color=INK, fontsize=9.5)
b.text(12, 0.795, "it can turn\nswaps over and\nis spread out", color=INK, fontsize=9.5)
fig.savefig(os.path.join(HERE, "a_wall_that_closes_and_a_pattern_that_does_not_last.png"))
