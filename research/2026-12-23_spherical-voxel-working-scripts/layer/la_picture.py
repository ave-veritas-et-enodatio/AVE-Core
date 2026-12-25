"""Draws how_thick_the_layer_is.png: a cut through the four-port net with its layer, and the electron's weight over what the between state costs.
Usage: la_picture.py <out>      (needs matplotlib)"""
import os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.interpolate import CubicSpline
from scipy.ndimage import map_coordinates, spline_filter

import la_flat
from la_net import AREA, Net
from la_reach import front, runs
from la_ripple import FACE, SHARE

INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
STEPS = {10.: "#84b9f3", 15.: "#338ced", 20.: "#1757ac"}     # one hue, the narrower the edge the darker
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def cut(ax, R=15., n=72, amount=5.15536):
    """The plane through a voxel's middle that holds two of its ports."""
    net = Net(R, n)
    f, cost, left, _ = net.settle(net.start(amount), amount * AREA / net.a)
    pad = 8
    c = spline_filter(net.wide(f, pad), 3)
    r = R / net.a                                           # a voxel's radius, in sides of the cube
    wide, low, high = 3.1, -2.75, 1.95                       # in radii, from the voxel's middle
    u, z = np.meshgrid(np.linspace(-wide * r, wide * r, 760), np.linspace(low * r, high * r, 580))
    x = np.stack([u / np.sqrt(2), u / np.sqrt(2), z]) * n
    cell = np.floor(x / n)
    phi = (-1.) ** cell.sum(0) * map_coordinates(c, x - cell * n + pad, order=3, prefilter=False)
    colors = LinearSegmentedColormap.from_list("d", [(0, "#f9b796"), (.5 - FACE / 2 * .55, "#f5e6de"), (.5, "#efefef"), (.5 + FACE / 2 * .55, "#dfe9f5"), (1, "#9dc8f7")])
    ax.imshow(phi, origin="lower", extent=[-wide, wide, low, high], cmap=colors, vmin=-1, vmax=1, interpolation="bilinear")
    X = np.linspace(-wide, wide, 760), np.linspace(low, high, 580)
    ax.contour(*X, phi, levels=[FACE], colors=[BLUE], linewidths=2.2)
    ax.contour(*X, phi, levels=[-FACE], colors=[ORANGE], linewidths=2.2, linestyles="solid")
    ax.text(0, .02, "voxel", color=INK, fontsize=10, ha="center", va="center")
    ax.text(0, -2.05, "gap", color=INK, fontsize=10, ha="center", va="center")
    ax.text(-1.64, 1.25, "gap", color=INK, fontsize=10, ha="center", va="center")
    ax.text(1.64, 1.25, "gap", color=INK, fontsize=10, ha="center", va="center")
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    return phi


def weights(ax):
    p, C = 4, front(4)
    for R, rows in runs().items():
        if R not in STEPS:
            continue
        x = np.array([r["amount, as a flat layer's thickness in edges"] for r in rows])
        c = CubicSpline(x, np.log([r["cost"] for r in rows]))
        w = CubicSpline(x, [np.log(C(r["cost"]) * r["mean of exp(-p L)"]["4"] / SHARE) for r in rows])
        turn = [q for q in c.derivative().roots(extrapolate=False) if c(q, 2) > 0][0]
        t = np.linspace(x[0], turn, 200)
        ax.plot(100 * np.exp(c(t)), np.exp(w(t)), color=STEPS[R], lw=2.4, solid_capstyle="round", zorder=4)
        ax.plot(100 * np.exp(c(turn)), np.exp(w(turn)), "o", ms=9, color=STEPS[R], mec="white", mew=1.6, zorder=6)
        end = 100 * np.exp(c(turn)), np.exp(w(turn))
        ax.annotate("edge 1/%d" % R + (" of a voxel's radius" if R == 20 else ""), end, {10.: (5.6, .33), 15.: (2.65, .02), 20.: (1.55, .0029)}[R], color=INK, fontsize=9.3, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=7, relpos=(0, .5)))
    d = np.geomspace(.0035, .09, 60)
    ax.plot(100 * d, [la_flat.share(p, q) / SHARE for q in d], color="#9c9c9c", lw=1.6, ls=(0, (4, 3)), zorder=3)
    ax.text(2.3, 175, "flat, no necks", color=SOFT, fontsize=9.3, ha="right", va="center")
    ax.axhline(1, color=INK, lw=1.3, zorder=5)
    ax.text(.335, 1.25, "the electron", color=INK, fontsize=9.6, fontweight="bold", ha="left", va="bottom")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(.32, 10.5)
    ax.set_ylim(1.3e-3, 2e3)
    ax.set_xticks([.5, 1, 2, 5, 10], ["0.5 %", "1 %", "2 %", "5 %", "10 %"])
    ax.set_yticks([.01, 1, 100], ["0.01", "1", "100"])
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xlabel("cost of the state between, over the medium's own energy", color=SOFT, fontsize=9)


if __name__ == "__main__":
    fig = plt.figure(figsize=(11.4, 5.2), dpi=160, facecolor="white")
    grid = fig.add_gridspec(1, 2, left=.015, right=.985, top=.80, bottom=.215, wspace=.16, width_ratios=[1.28, 1])
    a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1])
    cut(a)
    weights(b)
    for ax in (a, b):
        for side in ("top", "right", "left", "bottom"):
            ax.spines[side].set_visible(False)
        ax.tick_params(which="both", length=0, labelcolor=SOFT, labelsize=9)
    b.grid(axis="y", color=GRID, lw=1, zorder=0)
    b.set_axisbelow(True)
    box = a.get_position()
    for ax, left, title, below in ((a, .015, "A layer that is neither voxel nor gap (gray)", "A cut through a voxel and two of its ports. The electron's left half runs along\nthe blue face and its right half along the orange one."),
                                   (b, b.get_position().x0 - .035, "Less cost, thicker layer, lighter electron", "Weight in units of the electron's. Each line ends in a dot: with less cost\nthe layer eats up voxels and gaps, so there is a lightest electron.")):
        fig.text(left, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom")
        fig.text(left, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
    fig.text(.015, .02, "Calculated on paper and not checked by anyone else. An edge is the length over which the medium goes from one state to the next. How fast a wave dies out in the\nlayer (4 nepers over one edge) is put in, and so is the level of 174 GeV that joins the halves. Left: edge 1/15 of a voxel's radius, at the electron's weight.", color=SOFT, fontsize=8.3, linespacing=1.35)
    fig.savefig(sys.argv[1], facecolor="white")
