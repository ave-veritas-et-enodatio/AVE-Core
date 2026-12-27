"""Two pictures for question 157r (section 9MG).
a_new_voxel_asks_for_the_flip_rule.png: an electron's way through one corner, before and after a new voxel has come in there. Drawn to look at; the counts are by hand.
a_shrinking_seam_has_to_act_like_a_short_wire.png: the level of the flicker while a foam's voxels drift through seven swaps, for two laws of how a seam hands an electron on
(co_recut.py film evened 24 1; the moments of the swaps from co_recut.py drift evened 24 1).
Usage: co_recut_picture.py [folder to write to]"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon

from co_common import HERE, OUT
from co_picture import BLUE, FOUR, INK, ORANGE, PALE, RIM, SOFT, look

TURN = 38


def badge(ax, at, color, size=.062, flips=True):
    """A place where the count turns over (a minus), or a corner that lets it pass as it is (hollow)."""
    ax.add_patch(Circle(at, size, facecolor=color if flips else "white", edgecolor="white" if flips else RIM, lw=1.5, zorder=8))
    if flips:
        ax.plot([at[0] - .5 * size, at[0] + .5 * size], [at[1]] * 2, color="white", lw=2.2, solid_capstyle="round", zorder=9)


def geometry(ax, new):
    ends, small = look(FOUR, TURN), look(FOUR * .46, TURN)
    way = (2, 0)                                                # in by one seam, out by another
    if new:
        for i in range(4):
            ax.add_patch(Polygon(np.delete(small, i, 0), closed=True, facecolor=PALE, alpha=.6, edgecolor="none", zorder=1))
        for i in range(4):
            for j in range(i):
                on = {i, j} == set(way)
                ax.plot(*small[[i, j]].T, color=BLUE if on else RIM, lw=6 if on else 4, solid_capstyle="round", zorder=4 if on else 2)
    for i in range(4):
        start = small[i] if new else np.zeros(2)
        on = i in way
        ax.plot(*np.array([start, ends[i]]).T, color=BLUE if on else RIM, lw=6 if on else 4, solid_capstyle="round", zorder=4 if on else 2)
    for i in way:
        badge(ax, .5 * (ends[i] + (small[i] if new else 0)), BLUE)
        if new:
            badge(ax, small[i], ORANGE)
    if new:
        badge(ax, small[list(way)].mean(0), BLUE)
    else:
        badge(ax, np.zeros(2), ORANGE)
    a, b = ends[way[0]], ends[way[1]]
    for tip, tail in ((a * 1.02, a * 1.34), (b * 1.34, b * 1.02)):
        ax.annotate("", xy=tip, xytext=tail, arrowprops=dict(arrowstyle="-|>,head_length=.7,head_width=.35", color=INK, lw=1.8, shrinkA=0, shrinkB=0))
    ax.set_aspect("equal"), ax.set_xlim(-1.25, 1.25), ax.set_ylim(-1.0, 1.42), ax.axis("off")


def voxel(folder):
    fig = plt.figure(figsize=(9, 8.1), dpi=200)
    fig.text(.5, .955, "A new voxel puts one more seam and one more corner\non the electron's way", fontsize=16, fontweight="bold", color=INK, ha="center", va="center", linespacing=1.25)
    for x, new, name, under in ((.05, False, "before", "2 seams and 1 corner"), (.52, True, "after a new voxel has come in", "3 seams and 2 corners")):
        ax = fig.add_axes([x, .41, .43, .42])
        geometry(ax, new)
        fig.text(x + .215, .865, name, fontsize=12.5, fontweight="bold", color=INK, ha="center")
        fig.text(x + .215, .405, under, fontsize=11.5, color=SOFT, ha="center")
    ax = fig.add_axes([0, 0, 1, .375])
    ax.set_xlim(0, 9), ax.set_ylim(0, 3.04), ax.axis("off")
    ax.plot([.45, 8.55], [2.78, 2.78], color=RIM, lw=1)
    for y, corners, name, counts, says in ((2.2, True, "Seams flip the count,\ncorners do, too", ("3 flips", "5 flips"), "odd stays odd:\nnothing shows"),
                                           (1.15, False, "Seams flip it,\ncorners don't", ("2 flips", "3 flips"), "even turns odd: it now\ncounts the other way round")):
        ax.text(.45, y, name, fontsize=11, fontweight="bold", color=INK, va="center", linespacing=1.35)
        for x, many, count in ((3.2, 3, counts[0]), (5.05, 5, counts[1])):
            for k in range(many):
                badge(ax, (x + .27 * k, y + .13), ORANGE if k % 2 else BLUE, .115, flips=corners or not k % 2)
            ax.text(x + .135 * (many - 1), y - .24, count, fontsize=10.5, color=INK, ha="center", va="center")
        ax.text(6.72, y, says, fontsize=11, color=INK, va="center", linespacing=1.35)
    badge(ax, (.56, .5), BLUE, .1)
    ax.text(.76, .5, "a seam: the pair of half units left on it counts a minus if it is read from its other end", fontsize=9.6, color=SOFT, va="center")
    badge(ax, (.56, .2), ORANGE, .1)
    ax.text(.76, .2, "a corner under the flip rule. Counted is a way that is gone twice. On paper, read by nobody else yet.", fontsize=9.6, color=SOFT, va="center")
    fig.savefig(folder / "a_new_voxel_asks_for_the_flip_rule.png", facecolor="white")


def wire(folder):
    t, _, stays, short = np.array(json.loads((OUT / "recut_film_evened_24_1.json").read_text())).T
    swaps = [r["at"] for r in json.loads((OUT / "recut_drift_evened_24_1.json").read_text())["rows"] if r["at"] <= t[-1]]
    fig = plt.figure(figsize=(9, 5.4), dpi=200)
    fig.text(.09, .935, "A seam that shrinks to nothing has to act like a very short wire", fontsize=14.5, fontweight="bold", color=INK, va="center")
    fig.text(.09, .875, "The vacuum's flicker while the voxels of a foam drift through seven swaps, one kind of particle", fontsize=10.5, color=SOFT, va="center")
    ax = fig.add_axes([.09, .17, .87, .65])
    for x in swaps:
        ax.axvline(x, color=PALE, lw=1.2, zorder=0)
    ax.axhline(0, color=RIM, lw=1, zorder=1)
    ax.plot(t, stays - stays[0], color=ORANGE, lw=2, zorder=3)
    ax.plot(t, short - short[0], color=BLUE, lw=2, zorder=4)
    ax.text(.0102, 6.25, "a seam keeps its strength as it shrinks: a jolt at every swap", fontsize=10.5, color=INK, va="center")
    ax.text(.0046, -3.6, "a seam gets stronger the shorter it is,\nso its two corners become one: no jolt", fontsize=10.5, color=INK, va="center", linespacing=1.4)
    ax.annotate("", xy=(.0118, -1.35), xytext=(.0104, -2.75), arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    ax.set_xlim(0, t[-1]), ax.set_ylim(-7.4, 7.2)
    ax.set_yticks([-6, -3, 0, 3, 6]), ax.set_xticks([0, .01, .02, .03]), ax.tick_params(length=0, colors=SOFT, labelsize=10)
    ax.set_xlabel("how far the voxels have drifted, in voxel distances (thin lines: swaps)", fontsize=10.5, color=SOFT, labelpad=8)
    ax.set_ylabel("level of the flicker, in pairs (1 pair is 1,769 J)", fontsize=10.5, color=SOFT, labelpad=6)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    fig.savefig(folder / "a_shrinking_seam_has_to_act_like_a_short_wire.png", facecolor="white")


if __name__ == "__main__":
    to = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    voxel(to)
    wire(to)
