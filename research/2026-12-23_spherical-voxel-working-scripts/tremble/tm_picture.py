"""Draws trembling_boundary.png: what the shaking does to the valley that holds voxel and gap level, and which pushes fade or grow
on the way out from the grain. Usage: tm_picture.py <sums.json> <push.json> <out>          (needs matplotlib)"""
import json, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, GRID, PALE, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#a8a8a8", "#257de0", "#f47230", "#00b894"
sums, push = (json.load(open(f)) for f in sys.argv[1:3])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
COUNT, STILL = "20", 3.                                                     # ripples a voxel, stillness


def valley(ax):
    x = np.linspace(-.105, .105, 400); held = sums["count without an edge, grid 20, held: voxels"]
    tilt = sums["slope of the half quanta with the share, stiff films, voxels held, all phases"]["0.025"][COUNT]
    give = held["over x^2"]["0.05"][held["counts"].index(float(COUNT))]
    still = 47.45 * x ** 2 + 149 * x ** 4; shaken = still + (tilt * x + give * x ** 2) / STILL
    for y, tone, wide in ((still, PALE, 2.2), (shaken, INK, 2.4)):
        k = int(np.argmin(y)); ax.plot(50 + 100 * x, y, color=tone, lw=wide, zorder=3)
        ax.plot([50 + 100 * x[k]], [y[k]], marker="o", ms=9, color=tone, mec="white", mew=1.6, zorder=5)
    k = int(np.argmin(shaken)); ax.axvline(50, color=GRID, lw=1, zorder=1)
    ax.set_xlim(39.4, 60.6); ax.set_ylim(-.13, .58); ax.set_xticks([40, 45, 50, 55, 60], ["40%", "45%", "50%", "55%", "60%"]); ax.set_yticks([])
    for side in ("top", "right", "left"): ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(color=GRID, labelcolor=SOFT, labelsize=9)
    ax.set_xlabel("voxels' share of space", color=SOFT, fontsize=9); ax.text(50.35, .575, "energy", color=SOFT, fontsize=8.8, va="top")
    ax.text(43.0, .165, "standing still", color=SOFT, fontsize=9.8, ha="right"); ax.text(57.3, -.045, "trembling", color=INK, fontsize=9.8, ha="left")
    ax.text(50 + 100 * x[k], shaken[k] - .035, "the floor moves: voxels swell", color=INK, fontsize=9.2, ha="center", va="top")


def pushes(ax):
    c = push["curves, distance in m and strength"]
    for name, tone in (("charge", BLUE), ("weak", AQUA), ("color", ORANGE)):
        r = np.array(c[name]); ax.plot(r[:, 0], r[:, 1], color=tone, lw=2.2, zorder=3)
        for i in (0, -1): ax.plot([r[i, 0]], [r[i, 1]], marker="o", ms=8, color=tone, mec="white", mew=1.6, zorder=5)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(1.5e-28, 3e-11); ax.set_ylim(.0052, 1.6)
    ax.set_xticks([1e-27, 1e-23, 1e-19, 1e-15], ["$10^{-27}$ m", "$10^{-23}$ m", "$10^{-19}$ m", "$10^{-15}$ m"]); ax.set_yticks([.01, .1, 1], ["0.01", "0.1", "1"])
    ax.minorticks_off(); ax.grid(axis="y", color=GRID, lw=.8, zorder=0)
    for side in ("top", "right", "left"): ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(axis="both", length=0, labelcolor=SOFT, labelsize=9)
    ax.set_xlabel("distance, from the voxel spacing out to the electron's own length", color=SOFT, fontsize=9)
    last = {k: v[-1] for k, v in c.items()}
    ax.text(last["color"][0] * 3, last["color"][1], "the color push grows\nand takes hold at the\nsize of a proton", color=INK, fontsize=9.4, va="top", linespacing=1.35)
    ax.text(last["weak"][0] * 3, last["weak"][1], "the weak push grows until its\ncarriers' weight cuts it off", color=INK, fontsize=9.4, va="center", linespacing=1.35)
    ax.text(1e-19, .0106, "charge fades by %.0f per cent" % push["charge fades by, per cent"], color=INK, fontsize=9.4, va="bottom")


fig = plt.figure(figsize=(11.4, 4.8), dpi=160, facecolor="white"); grid = fig.add_gridspec(1, 2, left=.03, right=.985, top=.77, bottom=.165, wspace=.13, width_ratios=[1, 1.18])
a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]); valley(a); pushes(b)
for ax, title, below in ((a, "The trembling loosens the hold", "The valley gets shallower. If the net holds only the voxels, its floor\nmoves too, and that small offset would be the electron's weight."),
                         (b, "What screening does to each push", "Strength of the three pushes. The shaking of the waves at rest lets\ncharge fade a little on the way out, and lets the other two grow.")):
    x = ax.get_position().x0 - (.016 if ax is a else .012)
    fig.text(x, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom"); fig.text(x, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
fig.text(.014, .018, "Left: calculated on the four-port net, 20 ripples a voxel, at a stillness of 3 so that it can be seen; the electron's weight asks for about $10^{14}$ times more.\nRight: arithmetic on published strengths.", color=SOFT, fontsize=8.3, linespacing=1.35)
fig.savefig(sys.argv[3], facecolor="white")
