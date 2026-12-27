"""A crooked corner of an uneven foam, how much its four ports share before and after the vacuum's flicker has turned them, and what the next best way to count costs the vacuum more.
Writes the_ports_of_a_crooked_corner_end_at_right_angles.png. The corner is the most uneven one of a foam of 12 voxels, as it fell (co_uneven.py, tie by area, seed 1); the ranges on the
right come from uneven_sums.json (light electron, half-way sums) and, for even nets, from section 9MC.
Usage: co_uneven_picture.py [folder to write to]"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle

import co_wind
from co_common import HERE, OUT
from co_picture import BLUE, INK, ORANGE, PALE, RIM, SOFT
from co_uneven import foam

JOULE = 1769.
EVEN = 285, 376                                         # section 9MC: net of four ports, Kelvin's foam, Weaire and Phelan's, the smallest whole foam


def crosstalk(W, net, at, c):
    """How much each two ports of corner c share: 1 for the same turn, 0 for turns at right angles."""
    w = np.array([W[e, k] for e in range(len(net.seams)) for k in (0, 1) if at[e, k, 0] == c])
    return (w @ w.T) ** 2


def most_uneven(net, length, pair):
    """The corner whose seams differ most in length, among those with no seam so short that it can't be drawn."""
    best, where = 0, None
    for c in range(net.n):
        e = [k for k, x in enumerate(net.seams) if c in x]
        if len(e) == 4 and min(length[e]) > .1 and np.ptp(length[e]) * np.ptp(pair[e]) > best:
            best, where = np.ptp(length[e]) * np.ptp(pair[e]), c
    return where


def best_view(ways):
    """Of many ways to look at the corner the one that hides no seam: the smallest angle between two of them on paper, and the most shortened one, as large as can be."""
    best, look = 0, None
    for draw in range(4000):
        q = np.linalg.qr(np.random.default_rng([3, draw]).normal(size=(3, 3)))[0]
        p = np.array([(q @ n)[:2] for n in ways])
        a = np.sort(np.arctan2(p[:, 1], p[:, 0]))
        good = min(np.diff(np.r_[a, a[0] + 2 * np.pi]).min() / 1.6, np.linalg.norm(p, axis=1).min())
        if good > best:
            best, look = good, q
    return look


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    net, (step, pair, price), length = foam("fell", 12, 1, "area")
    c = most_uneven(net, length, pair)
    co_wind.even = lambda *_: (step, pair, price)
    at = co_wind.places(net)[0]
    m = len(net.seams)
    first = np.repeat(co_wind.nearly_none(np.random.default_rng([157, 11, 1]), (m, 2, 2), 10.)[:, :, :1], 2, 2)      # as wind_many draws it
    last = co_wind.wind_many(net, price, np.ones(m), 1)["W"]
    before, after = (crosstalk(W[:, :, 0], net, at, c) for W in (first, last))
    print("corner", c, "shares before", before.round(3).tolist(), "after", after.round(6).tolist())

    fig = plt.figure(figsize=(12, 5.1), dpi=200)
    fig.text(.035, .935, "However crooked a corner of the foam, its four ports end up at right angles to each other by themselves", fontsize=14, fontweight="bold", color=INK, va="center")
    # the corner
    ax = fig.add_axes([.03, .2, .235, .56])
    way = [(np.array(net.way[e]) / np.linalg.norm(net.way[e]) * (1 if net.seams[e][0] == c else -1), length[e], pair[e]) for e, x in enumerate(net.seams) if c in x]
    look = best_view([n for n, _, _ in way])
    for k, (n, l, g) in enumerate(way):
        p = look @ n * l
        ax.plot([0, p[0]], [0, p[1]], color=BLUE, lw=2.2 + 5 * g, solid_capstyle="round", zorder=2)
        q = p[:2] / np.linalg.norm(p[:2]) * (np.linalg.norm(p[:2]) + .085)
        ax.text(*q, str(k + 1), fontsize=12, color=INK, ha="center", va="center", fontweight="bold")
    ax.scatter([0], [0], s=150, color=INK, zorder=3)
    ax.set_aspect("equal"), ax.axis("off"), ax.margins(.12)
    fig.text(.148, .835, "A crooked corner", fontsize=11.5, color=INK, ha="center", fontweight="bold")
    fig.text(.148, .135, "four seams, no two alike,\nnot at the foam's usual 109 degrees", fontsize=9.6, color=SOFT, ha="center", va="center", linespacing=1.4)
    # what the ports share
    shade = LinearSegmentedColormap.from_list("share", [PALE, BLUE])
    for x0, share, name in ((.315, before, "at first"), (.48, after, "left to the vacuum's flicker")):
        ax = fig.add_axes([x0, .26, .128, .44])
        for i in range(4):
            for j in range(4):
                ax.add_patch(Rectangle((j + .04, 3 - i + .04), .92, .92, color=shade(share[i, j]), lw=0))
                if i != j:
                    ax.text(j + .5, 3.5 - i, f"{100 * share[i, j]:.0f}", ha="center", va="center", fontsize=9.5, color="white" if share[i, j] > .5 else INK)
        ax.set_xlim(0, 4), ax.set_ylim(0, 4), ax.set_aspect("equal")
        ax.set_xticks(np.arange(4) + .5, "1234"), ax.set_yticks(np.arange(4) + .5, "4321"), ax.tick_params(length=0, colors=SOFT, labelsize=10)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_title(name, fontsize=10, color=INK, pad=7)
    fig.text(.461, .835, "How much its ports share, in 100", fontsize=11.5, color=INK, ha="center", fontweight="bold")
    fig.text(.461, .135, "crosstalk between port 1, 2, 3 and 4:\n0 means at right angles, a channel of its own", fontsize=9.6, color=SOFT, ha="center", va="center", linespacing=1.4)
    # the lead
    lead = {}
    for d in json.loads((OUT / "uneven_sums.json").read_text()):
        if d["what"] == "rivals" and d["times"] == 1:
            run = np.cumsum(d["by"], 0)
            lead.setdefault(d["tie"], []).append(JOULE * (run[1:, 1:] - run[1:, :1]).mean(0).min())
    rows = [("even foams", *EVEN, BLUE), ("uneven foams", min(lead["area"]), max(lead["area"]), BLUE), ("uneven foams, if a short seam\nhands an electron on more strongly", min(lead["length"]), max(lead["length"]), ORANGE)]
    ax = fig.add_axes([.655, .235, .315, .51])
    for k, (name, a, b, col) in enumerate(rows):
        y = 2 - k
        ax.plot([0, 400], [y, y], color=PALE, lw=1, zorder=1)
        ax.plot([a, b], [y, y], color=col, lw=9, solid_capstyle="round", zorder=3)
        ax.text(0, y + (.27 if k < 2 else .37), name, fontsize=10, color=INK, va="center", linespacing=1.25)
        right = b < 300
        ax.text(b + 16 if right else a - 16, y, f"{a:.0f} to {b:.0f} J", fontsize=10.5, color=INK, va="center", ha="left" if right else "right", bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=2)
    ax.set_xlim(-4, 405), ax.set_ylim(-.45, 2.62), ax.set_yticks([]), ax.set_xticks([0, 100, 200, 300, 400]), ax.tick_params(length=0, colors=SOFT, labelsize=9.5)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(RIM)
    fig.text(.815, .835, "Your flip rule's lead over the next best", fontsize=11.5, color=INK, ha="center", fontweight="bold")
    fig.text(.815, .135, "what the vacuum would pay more for it,\nJ at each corner", fontsize=9.6, color=SOFT, ha="center", va="center", linespacing=1.4)
    fig.text(.035, .035, "Calculated, not measured, and not checked by anyone yet. Light electron, one kind of particle, voxels 3.5e-29 m apart. Ports: right angles among the ways a corner can be turned, not in space.",
             fontsize=8.4, color=SOFT, va="center")
    fig.savefig(folder / "the_ports_of_a_crooked_corner_end_at_right_angles.png", facecolor="white")
