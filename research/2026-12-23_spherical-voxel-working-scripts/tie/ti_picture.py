"""Draws a_bend_is_a_switch_two_depths_reach_all_nine.png: what is left of a coat's grip by the bend, and by two depths of the coat.
Usage: ti_picture.py <folder with bent_*.json, alone.json and depth_4.45.json> <out>      (needs matplotlib)"""
import json, os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import ti_depth as td

INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
here = lambda name: json.load(open(os.path.join(sys.argv[1], name + ".json")))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def switch(ax):
    films = [here("bent_" + s) for s in (".49", ".495", ".505", ".51")]
    x = np.array([f["average bend"] for f in films] + [0.]) * 1e3
    left = {g: 1e3 * np.array([f["grips"][g]["0.05"]["weight over level"] for f in films] + [here("alone")["formula's film, one half"]["grips"][g]["0.05"]]) for g in ("bulge", "on the spot")}
    i = np.argsort(x)
    ax.plot(x[i], left["bulge"][i], color=BLUE, lw=2.3, marker="o", ms=8, mec="white", mew=1.4, zorder=3)
    ax.plot(x[i], left["on the spot"][i], color=ORANGE, lw=2.3, marker="o", ms=8, mec="white", mew=1.4, zorder=4)
    ax.text(-13.2, 13.6, "coat that feels the bulge,\nor the motion along it", color=INK, fontsize=9.3, va="bottom", linespacing=1.35)
    ax.text(18.6, .75, "a bend with no coat,\nor a coat that\ngrips on the spot", color=INK, fontsize=9.3, va="bottom", ha="right", linespacing=1.35)
    ax.annotate("the electron would need\na bend of 0.003 here", (0, 0), (0, 5.6), color=INK, fontsize=9.3, ha="center", va="bottom", linespacing=1.35, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=7))
    ax.set_xlim(-19.5, 19.5)
    ax.set_ylim(-.9, 18)
    ax.set_yticks([0, 5, 10, 15])
    ax.set_xticks([-17.4, -8.7, 0, 8.8, 17.6], ["51 %\n−17", "50.5 %\n−9", "50 %\n0", "49.5 %\n9", "49 %\n18"])
    ax.set_xlabel("space inside voxels; below it the average bend, in thousandths", color=SOFT, fontsize=9)


def depth(ax):
    M = td.stores(4.45)
    r = 1 - np.linspace(0, .27, 109)
    ax.plot(100 * (1 - r), [td.weight(M, a) for a in r], color=BLUE, lw=2.3, zorder=2)
    nine = here("depth_4.45")["found"]["B smaller"]["the nine: weight over level at the voxel's scale, smaller store below larger by"]
    put = {"top": (1., 1.1, "left"), "tau": (.8, 1.25, "left"), "bottom": (-.8, .75, "right"), "charm": (.8, 1.2, "left"), "muon": (.8, 1.2, "left"), "strange": (.8, 1.2, "left"), "down": (.75, 1.45, "left"), "up": (-.85, .95, "right"), "electron": (.75, .72, "left")}
    for k, (y, d) in nine.items():
        ax.plot(100 * d, y, "o", ms=10 if k == "electron" else 8, color=ORANGE if k == "electron" else BLUE, mec="white", mew=1.4, zorder=4 if k == "electron" else 3)
        a, b, side = put[k]
        ax.text(100 * d + a, y * b, k, color=INK, fontsize=9.3, ha=side, va="center", fontweight="bold" if k == "electron" else "normal")
    ax.set_yscale("log")
    ax.set_xlim(-.6, 30)
    ax.set_ylim(4e-7, 2.2)
    ax.set_yticks([1, 1e-2, 1e-4, 1e-6], ["all of it", "1 in 100", "1 in 10,000", "1 in a million"])
    ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xticks([0, 5, 10, 15, 20, 25], ["alike", "5 %", "10 %", "15 %", "20 %", "25 %"])
    ax.set_xlabel("how far the store of one half's strand lies below the other's", color=SOFT, fontsize=9)


fig = plt.figure(figsize=(11.4, 5.1), dpi=160, facecolor="white")
grid = fig.add_gridspec(1, 2, left=.045, right=.985, top=.80, bottom=.235, wspace=.27, width_ratios=[1, 1.02])
a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1])
switch(a)
depth(b)
for ax in (a, b):
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=1, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(which="both", length=0, labelcolor=SOFT, labelsize=9)
for ax, title, below in ((a, "A bend can switch on a coat, and no more", "Weight left to the electron, in thousandths of the most a coat could give.\nThe coat grips the voxels' side and the gaps' side alike."),
                         (b, "Two depths of one coat reach all nine weights", "Weight over what the coat gives when both halves sit at one depth.\nEach particle's setting is put in by hand. None is predicted.")):
    left = ax.get_position().x0 - (.03 if ax is a else .083)
    fig.text(left, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom")
    fig.text(left, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
fig.text(.015, .02, "Both assume that something hides the twins that come with the two halves. Nobody has shown what could do that in three dimensions. Left: calculated on five films with\nfour ports to a voxel. Right: calculated for a coat of 86 sheets; the nine weights are the measured ones, carried up to the voxel's scale.", color=SOFT, fontsize=8.3, linespacing=1.35)
fig.savefig(sys.argv[2], facecolor="white")
