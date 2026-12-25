"""Draws three_ports_do_not_do_it.png from the saved numbers: how far a wave leans to one hand on three ports, and the look ahead on four.
Usage: th_picture.py <out>      (needs matplotlib)"""
import json, os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import th_strand

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))


def leans(ax):
    rows = [r for r in load("sheets_three_14_3")["sheets"] if r["depth"] > 0]
    ax.plot([r["depth"] for r in rows], [r["lean"] for r in rows], "-o", color=BLUE, lw=2.2, ms=6.5, mec="white", mew=1.3, zorder=5)
    ax.text(.335, 5.4e-4, "the electron's wave,\nthree ports", color=INK, fontsize=9.6, ha="left", va="top", linespacing=1.3)
    for d in ("0.08", "0.2"):
        two = [q["lean"] for q in load("higher_three_14_2_" + d)["levels at rest"] if "lean" in q and q["level"] > 1][:4]
        ax.plot([float(d)] * len(two), two, "D", color=ORANGE, ms=6, mec="white", mew=1.2, zorder=5)
    ax.text(.235, .30, "shorter waves on the same\nsheets do feel the winding", color=INK, fontsize=9.6, ha="left", va="center", linespacing=1.3)
    ax.axhline(.998, color=INK, lw=1.3, zorder=4)
    ax.text(.73, 1.25, "what the weak force asks of the electron", color=INK, fontsize=9.6, fontweight="bold", ha="right", va="bottom")
    ax.set_yscale("log")
    ax.set_xlim(0, .74)
    ax.set_ylim(1.4e-5, 2.6)
    ax.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1], ["0.0001", "0.001", "0.01", "0.1", "1"])
    ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xticks([0, .2, .4, .6], ["0", "0.2", "0.4", "0.6"])
    ax.set_xlabel("how far below the middle of the boundary, in voxel radii", color=SOFT, fontsize=9)
    ax.grid(axis="y", color=GRID, lw=1, zorder=0)
    ax.set_axisbelow(True)


def ahead(ax, n=20):
    phi = (np.arange(n, 0, -1) - .5) / n
    e, V = np.linalg.eigh(th_strand.both(np.zeros(3), 4 + 1.4 * phi, -.5 * phi * 1.4 / .8, -1))
    P = V[:, np.argsort(abs(e))[:4]]
    voxel = np.r_[np.ones(8 * n), np.zeros(8 * n)]
    w, R = np.linalg.eigh(P.conj().T @ (voxel[:, None] * P))
    P = P @ R
    amount = (abs(P) ** 2).reshape(2 * n, 8, 4).sum(1)
    x = np.r_[-np.arange(n, 0, -1) + .5, np.arange(n, 0, -1) - .5]
    o = np.argsort(x)
    for a, color, name, at in ((amount[:, 2:].mean(1), BLUE, "left half", -11.8), (amount[:, :2].mean(1), ORANGE, "right half", 11.8)):
        ax.bar(x[o], a[o], .78, color=color, zorder=4)
        ax.text(at, .222, name, color=INK, fontsize=10, ha="center", va="bottom")
    ax.axvline(0, color=INK, lw=1.2, zorder=5)
    ax.text(0, -.018, "boundary: wound neither way", color=SOFT, fontsize=9, ha="center", va="top")
    ax.text(-19.5, -.018, "voxel: wound left", color=SOFT, fontsize=9, ha="left", va="top")
    ax.text(19.5, -.018, "gap: wound right", color=SOFT, fontsize=9, ha="right", va="top")
    ax.set_xlim(-20, 20)
    ax.set_ylim(0, .27)
    ax.set_xticks([])
    ax.set_yticks([])
    return x[o], amount[o], np.sort(abs(e))[:6]


if __name__ == "__main__":
    fig = plt.figure(figsize=(11.4, 5.0), dpi=160, facecolor="white")
    grid = fig.add_gridspec(1, 2, left=.062, right=.985, top=.79, bottom=.215, wspace=.12, width_ratios=[1, 1.02])
    a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1])
    leans(a)
    x, amount, low = ahead(b)
    print("levels", low, "most on a sheet", amount.max(), "at", x[amount.max(1).argmax()])
    for ax in (a, b):
        for side in ("top", "right", "left", "bottom"):
            ax.spines[side].set_visible(False)
        ax.tick_params(which="both", length=0, labelcolor=SOFT, labelsize=9)
    for left, title, below in ((.015, "Three ports do not sort left from right", "How far a wave on the voxels' side leans to one hand: 0 is an even mix, 1 a pure\nhalf. The electron's wave is too long to notice which way the net is wound."),
                               (b.get_position().x0, "Looked ahead, on four ports: mirror images", "If voxel and gap are the left- and right-wound form of one stuff, a strand holds\none half on each side. Shown is how much of each half is on each of 40 sheets.")):
        fig.text(left, .935, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom")
        fig.text(left, .92, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
    fig.text(.015, .02, "Calculated on paper and not checked by anyone else. Right: that the stuff is wound, and how strongly, is put in. It was looked at after the test and is not part of it.", color=SOFT, fontsize=8.3, linespacing=1.35)
    fig.savefig(sys.argv[1], facecolor="white")
