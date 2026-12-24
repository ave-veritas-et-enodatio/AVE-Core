"""Draws hill_valley_push.png from the saved outputs in this folder: energy against the voxels' share of space on the four-port
net, with tension alone, with stiffness alone, and with stiffness and a steady push. Usage: pr_picture.py <folder>"""
import json, os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = sys.argv[1]
films = json.load(open(os.path.join(folder, "family_four_28.json")))["offset: share, surface, bend, last step of the search"]
share, surface, bend = np.array([v[:3] for v in films.values()]).T
middle = films["+0.00"][0]
d = share - middle
even = lambda y: np.linalg.lstsq(np.c_[np.ones(len(d)), d ** 2, d ** 4], y, rcond=None)[0]
hill, valley = even(surface), even(2 * bend ** 2 * surface)             # in tension over radius, and in stiffness over radius cubed
x = np.linspace(-.105, .105, 400)
curve = lambda c: c[1] * x ** 2 + c[2] * x ** 4
shown = .03                                                            # the offset drawn; the electron's is 3e-16 at the coarsest spacing
push = 2 * valley[1] * shown + 4 * valley[2] * shown ** 3

INK, SOFT, GRID, LINE, BALL = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, panels = plt.subplots(1, 3, figsize=(11.4, 4.0), dpi=160, facecolor="white")
curves = [curve(hill), curve(valley), curve(valley) - push * x]
points = [surface - hill[0], 2 * bend ** 2 * surface - valley[0], 2 * bend ** 2 * surface - valley[0] - push * d]
titles = ["Tension alone: a hilltop", "A stiff surface: a valley", "Stiff, with a steady push"]
below = ["Voxel and gap cannot stay alike.\nOne side empties into the other.", "They rest exactly alike.\nThe electron weighs nothing.",
         "They rest slightly unequal, steadily so.\nThat offset is the electron's weight."]
for n, (ax, y, p) in enumerate(zip(panels, curves, points)):
    size = y.max() - y.min()
    ax.axvline(50, color=GRID, lw=1, zorder=0)
    ax.plot(50 + 100 * x, y, color=LINE, lw=2, solid_capstyle="round", zorder=2)
    ax.plot(50 + 100 * d, p, ls="none", marker="o", ms=3.5, color=LINE, zorder=3)
    rest = 100 * shown if n == 2 else 0
    level = np.interp(rest / 100, x, y)
    ax.plot([50 + rest], [level + .055 * size], ls="none", marker="o", ms=13, color=BALL, mec="white", mew=2, zorder=4)
    if n == 0:
        for sign in (1, -1):
            ax.annotate("", (50 + sign * 4.6, level - .10 * size), (50 + sign * 1.3, level + .045 * size),
                        arrowprops=dict(arrowstyle="->", color=SOFT, lw=1.3))
    if n == 2:
        low = level - .10 * size
        ax.annotate("", (50 + rest, low), (50, low), arrowprops=dict(arrowstyle="<->", color=SOFT, lw=1.2, shrinkA=0, shrinkB=0))
        ax.text(50 + rest / 2, low - .035 * size, "offset", color=INK, ha="center", va="top", fontsize=9)
    ax.set_ylim(y.min() - (.26 if n == 2 else .12) * size, y.max() + .16 * size)
    ax.set_xlim(39, 61)
    ax.set_xticks([40, 45, 50, 55, 60], ["40", "45", "50", "55", "60%"])
    ax.set_yticks([])
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(axis="x", color=GRID, labelcolor=SOFT, labelsize=9)
    ax.set_title(titles[n] + "\n", color=INK, loc="left", fontsize=11.5, fontweight="bold", pad=22)
    ax.text(0, 1.03, below[n], transform=ax.transAxes, color=SOFT, fontsize=9.5, va="bottom", linespacing=1.35)
    ax.set_xlabel("space inside voxels", color=SOFT, fontsize=9)
panels[0].set_ylabel("energy", color=SOFT, fontsize=9)
fig.text(.012, .012, "Four-port net, from calculated shapes (small dots). The push is drawn some 10$^{14}$ times too strong, so that the offset can be seen.", color=SOFT, fontsize=8.5)
fig.subplots_adjust(left=.035, right=.985, top=.74, bottom=.185, wspace=.12)
fig.savefig(os.path.join(folder, "hill_valley_push.png"), facecolor="white", bbox_inches="tight", pad_inches=.14)
print("curvatures: tension %.3f, stiffness %.3f" % (2 * hill[1], 2 * valley[1]))
