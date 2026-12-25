"""Draws the two figures of the result note from the json files of this folder.

Run after the other fn_ scripts: python fn_figures.py   (needs matplotlib)
"""
import json
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import fn_common as fn

LIGHT, MID, DARK, AQUA = "#7db3f0", "#257de0", "#0b3f85", "#00a37a"
INK, SOFT, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Liberation Sans", "DejaVu Sans"], "font.size": 11,
                     "text.color": INK, "axes.edgecolor": AXIS, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1, "figure.facecolor": "white",
                     "mathtext.fontset": "custom", "mathtext.rm": "Liberation Sans"})


def read(name):
    return json.loads((fn.HERE / name).read_text())


def ten(p):
    return rf"$\mathrm{{10^{{{p}}}}}$"


# ------------------------------------------------------------ 1. how large may a voxel be for a clear sky
num = read("lines.json")
g, w = num["Q647"]["g"], num["Q648"]["w"][-1]
side = np.logspace(-39, -26, 400)
like = 6 * np.pi / (fn.SKY_K ** 4 * side ** 3 * g) / (1e3 * fn.PC)
true = 6 * np.pi / (fn.SKY_K ** 8 * side ** 7 * w) / (1e3 * fn.PC)
fig, ax = plt.subplots(figsize=(9.4, 5.2), dpi=160)
top, low = 1e9, 1e-9
for y, col in ((like, MID), (true, AQUA)):
    ok = (y < top) & (y > low)
    ax.plot(side[ok], y[ok], color=col, lw=2.6, solid_capstyle="round", zorder=3)
ax.axhline(8, color=INK, lw=1.4, zorder=2)
ax.annotate("needed: 8 kpc", (1.4e-39, 8), (0, 5), textcoords="offset points", va="bottom", fontweight="bold")
for x, name, ha, dx in ((fn.PLANCK, "Planck length", "left", 6), (4.0e-29, "largest voxel that\nshowers of light\nallow", "left", 6)):
    ax.axvline(x, color=SOFT, lw=1.1, ls=(0, (4, 3)), zorder=1)
    ax.annotate(name, (x, top), (dx, -2), textcoords="offset points", va="top", ha=ha, color=SOFT, fontsize=10.5)
for x, col in ((num["Q647"]["cube"], MID), (num["Q648"]["cube"], AQUA)):
    ax.plot(x, 8, "o", ms=10, mfc=col, mec="white", mew=2, zorder=4)
ax.annotate("identical contacts:\nclear only below 0.04\nPlanck lengths", (1.4e-39, 1e-3), va="center", ha="left")
ax.annotate("contacts sized by\ntheir place: clear up\nto $\\mathrm{8\\times10^{-29}}$ m", (2.6e-29, 1e-3), va="center", ha="right")
ax.set(xscale="log", yscale="log", xlim=(1e-39, 1e-26), ylim=(low, top), xlabel="size of a voxel (side of a cube that holds as much), m",
       ylabel="how far light of 3.3 PeV gets, kpc")
ax.set_xticks([10.0 ** p for p in range(-38, -25, 2)], [ten(p) for p in range(-38, -25, 2)])
ax.set_yticks([10.0 ** p for p in range(-8, 9, 4)], [ten(p) if p else "1" for p in range(-8, 9, 4)])
ax.minorticks_off()
ax.grid(True, color=GRID, lw=1)
ax.set_axisbelow(True)
ax.tick_params(length=0)
fig.suptitle("A net with no order can be clear, but not if its contacts are identical parts", x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.text(0.012, 0.905, "How far the most energetic light gets through a net with no order before it is scattered, by the size of a voxel", fontsize=10.5, color=SOFT)
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(fn.HERE / "how_large_a_voxel_leaves_the_sky_clear.png")
plt.close(fig)

# ------------------------------------------------------------ 2. gravity's waves with and without flat voxels
flat = [q for q in read("shape.json")["waves"] if q["corners"] == 512][0]
none = [q for q in read("round.json")["rounds"] if q["corners"] == 512][0]
fig, ax = plt.subplots(figsize=(9.4, 5.2), dpi=160)
xmax, ymax = 1.62, 105
for steps, col, lw, ls in (([1] * 12 + [math.sqrt(2)] * 24, SOFT, 1.6, (0, (4, 3))), (np.sqrt(flat["rate2"]), MID, 2.6, "-"), (np.sqrt(none["rate2"]), AQUA, 2.6, "-")):
    x = np.array([v for v in steps if v < xmax])
    ax.step(np.concatenate([[0], x, [xmax]]), np.concatenate([[0], np.arange(1, len(x) + 1), [len(x)]]), where="post", color=col, lw=lw, ls=ls,
            zorder=2 if col == SOFT else 3)
ax.annotate("with flat voxels:\nmany slow waves, each\non a few voxels round\na flat one", (0.72, 52), ha="right", va="center")
ax.annotate("no voxel flat:\ntwelve, then\ntwenty-four", (1.02, 24), ha="left", va="center")
ax.annotate("an even stuff\nwith two\nsideways waves", (1.43, 24), ha="left", va="center", color=SOFT, fontsize=10.5)
ax.set(xlim=(0, xmax), ylim=(0, ymax), xlabel="rate of the wave, over that of the longest light wave in the box", ylabel="waves at that rate or slower")
ax.set_xticks([0, 0.25, 0.5, 0.75, 1, 1.25, 1.5], ["0", "0.25", "0.5", "0.75", "1", "1.25", "1.5"])
ax.set_yticks([0, 12, 36, 60, 80, 100])
ax.grid(True, color=GRID, lw=1)
ax.set_axisbelow(True)
ax.tick_params(length=0)
fig.suptitle("Gravity's two waves stand alone on a net with no order if no voxel is flat", x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.text(0.012, 0.905, "Waves counted from the slowest up, in two boxes of 512 corners and some 3,300 voxels, with no angle missing at any corner", fontsize=10.5, color=SOFT)
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(fn.HERE / "gravitys_waves_counted_from_the_slowest_up.png")
