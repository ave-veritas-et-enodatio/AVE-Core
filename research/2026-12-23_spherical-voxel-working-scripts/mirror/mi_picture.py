"""Draws one_half_on_each_side.png: where the electron's two halves sit, and how well hidden a second weak force has to be.
Usage: mi_picture.py <out>      (needs matplotlib)"""
import json, math, os, sys

import numpy as np
import scipy.linalg as la
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import mi_paper as mp
import mi_sheets as ms

INK, SOFT, GRID, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230", "#00b894"
here = lambda name: json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", name + ".json")))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def sides(ax):
    M = ms.side(ms.thick(here("cut")["electron"]["sheets between half and boundary"]))
    both = np.concatenate([M, 8 - M[::-1]])
    x = np.arange(1, len(both) + 1) - len(M) - .5
    g, _, f = la.svd(ms.across(both))
    left, right = 100 * f[-1] ** 2, 100 * g[:, -1] ** 2
    for y, color in ((left, BLUE), (right, ORANGE)):
        on = y > .02                                        # below that the line would only lie on the axis
        ax.fill_between(x[on], 0, y[on], color=color, alpha=.12, lw=0)
        ax.plot(x[on], y[on], color=color, lw=2.3, solid_capstyle="round", zorder=3)
    top = max(left)
    ax.axvline(0, color=SOFT, lw=1.2, zorder=2)
    ax.text(0, top * 1.33, "the boundary", color=SOFT, fontsize=9.3, ha="center", va="bottom", bbox=dict(fc="white", ec="none", pad=1.5))
    for s, name in ((-1, "left half"), (1, "right half")):
        ax.text(s * 11.4, top * 1.06, name, color=INK, fontsize=10, fontweight="bold", ha="center", va="bottom")
    ax.annotate("only 3 in a million of the\ncoat's level gets across:\nthat is the electron's weight", (0, .25), (0, top * .50), color=INK, fontsize=9.3, ha="center", va="bottom", linespacing=1.35,
                bbox=dict(fc="white", ec="none", pad=2), arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=2), zorder=5)
    ax.set_xlim(-18.5, 18.5)
    ax.set_ylim(0, top * 1.45)
    ax.set_yticks([0, 5, 10, 15], ["0", "5 %", "10 %", "15 %"])
    ax.set_xticks([-15, -10, -5, 0, 5, 10, 15], ["15", "10", "5", "0", "5", "10", "15"])
    ax.set_xlabel("voxel's side          sheets of the coat, counted from the boundary          gap's side", color=SOFT, fontsize=9)


def window(ax):
    net, seen = mp.nets["cubic net"], mp.SECOND
    d = np.logspace(math.log10(mp.PLANCK), math.log10(mp.D), 121)
    lone = np.array([math.exp(mp.most(net, q)) * mp.HC / q for q in d])
    quark = np.array([math.exp(mp.most(net, q, mp.quarks(q))) * mp.HC / q for q in d])
    first, second = mp.row["cubic net"]["largest voxel for 6.4 TeV, m"], mp.q["cubic net"]["largest voxel for 6.4 TeV, m"]
    ax.fill_between(d, seen, np.maximum(lone, seen), color=BLUE, alpha=.10, lw=0)
    ax.fill_between(d, seen, np.maximum(quark, seen), color=AQUA, alpha=.28, lw=0)
    ax.plot(d, lone, color=BLUE, lw=2.3, zorder=3)
    ax.plot(d, quark, color=AQUA, lw=2.3, zorder=3)
    ax.axhline(seen, color=ORANGE, lw=2.3, zorder=3)
    for x, color in ((first, BLUE), (second, AQUA)):
        ax.plot([x], [seen], "o", ms=9, color=color, mec="white", mew=1.4, zorder=5)
    ax.text(9e-28, seen / 1.8, "looked for up to here,\nnot found", color=INK, fontsize=9.3, ha="right", va="top", linespacing=1.35)
    ax.annotate("the electron's limit:\nvoxels under $1.5\\times10^{-31}$ m", (first, seen), (1.3e-31, 1.6e5), color=INK, fontsize=9.3, ha="left", va="center", linespacing=1.35, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=6, relpos=(.12, 0)))
    ax.annotate("if quarks are built alike,\nthe neutron's limit:\nunder $1.3\\times10^{-33}$ m", (second, seen), (2.4e-35, 90), color=INK, fontsize=9.3, ha="left", va="center", linespacing=1.35, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=6))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(mp.PLANCK, 1.1e-27)
    ax.set_ylim(.8, 3e8)
    ax.set_yticks([1, 1e2, 1e4, 1e6, 1e8], ["1", "100", "10,000", "1 million", "100 million"])
    ax.set_xticks([mp.PLANCK, 1e-33, 1e-31, 1e-29, 5e-28], ["Planck\nlength", "$10^{-33}$", "$10^{-31}$", "$10^{-29}$", "$5\\times10^{-28}$"])
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xlabel("distance from voxel to voxel, m", color=SOFT, fontsize=9)


fig = plt.figure(figsize=(11.4, 5.1), dpi=160, facecolor="white")
grid = fig.add_gridspec(1, 2, left=.05, right=.985, top=.80, bottom=.235, wspace=.25, width_ratios=[1.04, 1])
a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1])
sides(a)
window(b)
for ax in (a, b):
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=1, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(which="both", length=0, labelcolor=SOFT, labelsize=9)
for ax, title, below in ((a, "The electron's two halves, one on each side", "Share of each half on each sheet of a coat that lies on both sides\nof the boundary. The two are mirror images, so they run equally fast."),
                         (b, "The right half would need a weak force of its own", "The most its carriers can weigh, in GeV, if the two halves are to run\nas equally fast as measured. Shaded: what is left.")):
    left = ax.get_position().x0 - (.035 if ax is a else .07)
    fig.text(left, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom")
    fig.text(left, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
fig.text(.015, .02, "Calculated on paper, checked by nobody separate. Left: one strand through 36 sheets; how thick a sheet is, is set to give the electron's weight. Right: for a\nvacuum with a grain in space and none in time, to a factor of a few. Both assume that something hides the halves' unseen twins, or that they never arise.", color=SOFT, fontsize=8.3, linespacing=1.35)
fig.savefig(sys.argv[1], facecolor="white")
