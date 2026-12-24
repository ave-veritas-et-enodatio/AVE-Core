"""Draws half_left_over.png: how a row of voxels shares its whole units, what sharing costs, and what the contact does to the half
unit left over at the end when the end moves on. Usage: rw_picture.py <folder>"""
import os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

INK, SOFT, BALL, RIM, BLUE, ORANGE = "#191919", "#666666", "#E9EDF3", "#A9B3C1", "#257DE0", "#F47230"
lean = np.radians(35.26)  # half of what the contact turns by at a voxel of the four-port net
step = lambda up: np.array([np.cos(lean), np.sin(lean) if up else -np.sin(lean)])


def ball(ax, at, radius=.5, **more):
    ax.add_patch(Circle(at, radius, facecolor=BALL, edgecolor=RIM, lw=1.1, **more))


def frame(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.set_aspect("equal")
    ax.axis("off")


def shared(ax):
    """A zigzag row; each voxel has two halves, each half is joined to the neighbor's."""
    at = [np.zeros(2)]
    for i in range(4):
        at.append(at[-1] + step(i % 2 == 0))
    for p in at:
        ball(ax, p)
    ways = [step(i % 2 == 0) for i in range(4)]
    for i, way in enumerate(ways):
        a, b = at[i] + .27 * way, at[i + 1] - .27 * way
        ax.plot(*np.array([a, b]).T, color=BLUE, lw=3, solid_capstyle="round", zorder=3)
        for q in (a, b):
            ax.add_patch(Circle(q, .095, color=BLUE, zorder=4))
    for p, way in ((at[0], np.array([-1, .0])), (at[-1], np.array([1, .0]))):
        q = p + .24 * way
        ax.add_patch(Circle(q, .105, color=ORANGE, zorder=4))
        ax.annotate("½ left over", q + [0, -.10], p + [0, -.86], color=ORANGE, fontsize=10, fontweight="bold", ha="center", va="top",
                    arrowprops=dict(arrowstyle="-", color=ORANGE, lw=1, shrinkA=1, shrinkB=1))
    frame(ax, (-.62, 3.9), (-1.35, 1.75))


def cost(ax):
    """The two ways to share, with the cost of what each contact passes on as a bar."""
    for base, name, passed in ((1.95, "Shared evenly:\n¾ each", (.5,) * 5), (-1.55, "In pairs:\n1 on average", (1, 0, 1, 0, 1))):
        for i in range(6):
            ball(ax, (i, base), .36)
        for i, s in enumerate(passed):
            high = .58 * s * (s + 1)
            ax.add_patch(Rectangle((i + .36, base + .50), .28, high, color=BLUE, lw=0))
            ax.text(i + .5, base + .60 + high, "¾" if s == .5 else "%d" % (s * (s + 1)), color=INK, fontsize=10, ha="center", va="bottom")
            ax.text(i + .5, base - .47, "½" if s == .5 else "%d" % s, color=SOFT, fontsize=10, ha="center", va="top")
        ax.text(5.62, base + .10, name, color=INK, fontsize=10.5, fontweight="bold", va="center", linespacing=1.3)
    frame(ax, (-.5, 7.6), (-2.45, 3.15))


def rolled(ax):
    """The end moves on twice; its half unit is turned by half a turn about each contact it passes."""
    at = [np.zeros(2), step(True), step(True) + step(False)]
    arrow = np.array([np.cos(np.radians(160)), np.sin(np.radians(160))])
    for i, p in enumerate(at):
        ball(ax, p)
        if i:
            way = at[i] - at[i - 1]
            ax.plot(*np.array([at[i - 1] - .62 * way, at[i] + .62 * way]).T, color=SOFT, lw=1, ls=(0, (4, 3)), zorder=1.5)
            arrow = 2 * (arrow @ way) * way - arrow
        ax.add_patch(FancyArrowPatch(p - .33 * arrow, p + .37 * arrow, arrowstyle="-|>", mutation_scale=17, lw=2.6, color=ORANGE, alpha=(.35, .62, 1)[i], zorder=5))
        if i:
            across = np.array([-way[1], way[0]])
            middle = (at[i] + at[i - 1]) / 2 - .02 * way
            ax.add_patch(FancyArrowPatch(middle - .40 * across, middle + .40 * across, connectionstyle="arc3,rad=.45", arrowstyle="-|>",
                                         mutation_scale=13, lw=1.9, color=BLUE, shrinkA=0, shrinkB=0, zorder=6))
    for i, name in enumerate(("before", "one step on", "two steps on")):
        ax.text(at[i][0], -.66 if i != 1 else at[1][1] + .60, name, color=SOFT, fontsize=10, ha="center", va="top" if i != 1 else "bottom")
    frame(ax, (-.8, 2.45), (-1.0, 1.35))


shows = [(shared, "Every voxel hands half of its\nwhole unit to each side", "At the two ends one half has no taker."),
         (cost, "Why: sharing evenly\ncosts less", "Under each contact: the units it passes on.\nThe bar: what that costs, S × (S + 1)."),
         (rolled, "When the end moves on, the contact\nrolls its half unit over", "Half a turn about the contact's axis at every step,\nif the voxels can roll on each other.")]
fig = plt.figure(figsize=(12.6, 4.6), dpi=170, facecolor="white")
for n, (draw, head, foot) in enumerate(shows):
    left = .012 + .335 * n
    draw(fig.add_axes((left, .17, .305, .62)))
    fig.text(left, .965, head, color=INK, fontsize=11.5, fontweight="bold", va="top", linespacing=1.3)
    fig.text(left, .135, foot, color=SOFT, fontsize=9.8, va="top", linespacing=1.4)
fig.savefig(os.path.join(sys.argv[1], "half_left_over.png"), facecolor="white", bbox_inches="tight", pad_inches=.12)
