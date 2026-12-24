"""Draws pair_and_weight.png: the two halves of the electron's wave as the two ways a wave runs on a pair of wires, and the electron's weight against the voxels' share of space with a partner and without one.
Usage: pa_picture.py          (needs curve_14_0.5.json and alone.json)"""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, PAIR, ALONE = "#191919", "#666666", "#e7e7e7", "#f47230", "#257de0"
load = lambda name: np.array(json.load(open(os.path.join(HERE, name + ".json")))["share and weight, v/R"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def pair(ax):
    x = np.linspace(0, 1, 400)
    for base, sign, name in ((.735, 1, "in step: the right-handed half"), (.235, -1, "opposed: the left-handed half")):
        for y, s, side in ((base + .095, 1, "voxel"), (base - .095, sign, "gap")):
            ax.plot([0, 1], [y, y], color="#c9c9c9", lw=1.2, zorder=1); ax.plot(x, y + s * .052 * np.sin(2 * np.pi * 2.5 * x), color=INK, lw=2, zorder=3, solid_capstyle="round"); ax.text(-.025, y, side, ha="right", va="center", color=SOFT, fontsize=9.2)
        ax.text(0, base + .185, name, ha="left", va="bottom", color=INK, fontsize=10)
    ax.set_xlim(-.15, 1.02); ax.set_ylim(0, 1); ax.axis("off")


def share(ax):
    for name, tone in (("curve_14_0.5", PAIR), ("alone", ALONE)):
        r = load(name); ax.plot(100 * r[:, 0], r[:, 1], color=tone, lw=2.2, zorder=3); k = int(np.argmin(r[:, 1])); ax.plot([100 * r[k, 0]], [r[k, 1]], marker="o", ms=9, color=tone, mec="white", mew=1.6, zorder=5)
    ax.axhline(0, color="#b9b9b9", lw=1, zorder=1); ax.set_xlim(43.6, 56.4); ax.set_ylim(-.045, .80); ax.set_xticks([44, 47, 50, 53, 56], ["44%", "47%", "50%", "53%", "56%"]); ax.set_yticks([0, .2, .4, .6], ["0", "0.2", "0.4", "0.6"])
    for side in ("top", "right", "left"): ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(color=GRID, labelcolor=SOFT, labelsize=9); ax.set_xlabel("voxels' share of space", color=SOFT, fontsize=9); ax.text(43.6, .795, "electron's weight, in speed over voxel radius", color=SOFT, fontsize=8.8, va="top")
    ax.text(50, .635, "alone: heavy at equal shares, unless a dial is set", color=INK, fontsize=9.8, ha="center", va="bottom"); ax.text(50, .175, "with a partner: nothing at equal shares,\nand a little for a little difference", color=INK, fontsize=9.8, ha="center", va="bottom", linespacing=1.35)


fig = plt.figure(figsize=(11.4, 4.8), dpi=160, facecolor="white"); grid = fig.add_gridspec(1, 2, left=.03, right=.985, top=.79, bottom=.135, wspace=.16); a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]); pair(a); share(b)
for x, title, below in ((.014, "The two sides as a pair of wires", "If the wires are exactly alike, neither kind ever turns into the other.\nIf they are a little unlike, one leaks into the other. That leak is the weight."),
                        (.531, "With a partner there is nothing to set", "Voxel and gap are exactly alike in both cases. Alone, the electron's\nweight is set by the grain. With a partner it is the difference in share.")):
    fig.text(x, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom"); fig.text(x, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
fig.text(.014, .018, "Left: a drawing, not a calculation. Right: calculated on the four-port net, 7 grains (alone) and 3.5 grains (with a partner) to a voxel radius.", color=SOFT, fontsize=8.3)
fig.savefig(os.path.join(HERE, "pair_and_weight.png"), facecolor="white")
