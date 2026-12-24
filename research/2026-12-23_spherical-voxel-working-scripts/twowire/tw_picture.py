"""Draws go_and_return.png: what running time backward does to a strip with a current out along one edge and back along the other, how
the end of such a strip walks, and where its end has the pair of states. Usage: tw_picture.py <folder>"""
import glob, json, os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

INK, SOFT, FACE, BACK, RIM, BLUE, ORANGE = "#191919", "#666666", "#EEF1F6", "#D5DBE4", "#A9B3C1", "#257DE0", "#F47230"
folder = sys.argv[1]


def frame(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.set_aspect("equal")
    ax.axis("off")


def ribbon(ax, y, half_twists, long=5.0, half=.42):
    """A strip seen from the gap side, twisted by so many right-handed half twists on its way, with its two wires and the turn-round
    of the current at its right end. At a crossing the wire that passes over is drawn last."""
    x = np.linspace(0, long, 601)
    angle = np.zeros_like(x)
    for n in range(half_twists):
        middle = long * (.56 if half_twists == 1 else (.42, .76)[n])
        angle += np.pi / (1 + np.exp(-(x - middle) / .13))
    up, high = half * np.cos(angle), half * np.sin(angle)
    for shown, color in ((np.cos(angle) >= 0, FACE), (np.cos(angle) <= 0, BACK)):  # the strip's two sides in two grays
        ax.fill_between(x, y - abs(up), y + abs(up), where=shown, color=color, lw=0, zorder=1)
    for sign, color in ((1, BLUE), (-1, ORANGE)):
        ax.plot(x, y + sign * up, color=color, lw=2.8, zorder=3 if sign < 0 else 2, solid_capstyle="butt")
    for sign, color in ((1, BLUE), (-1, ORANGE)):
        near = np.where((sign * high > 0) & (abs(up) < .8 * half), y + sign * up, np.nan)
        ax.plot(x, near, color="white", lw=6.5, zorder=4, solid_capstyle="butt")
        ax.plot(x, near, color=color, lw=2.8, zorder=5, solid_capstyle="butt")
    # the turn-round at the end: the go wire hands its current to the return wire
    t = np.linspace(np.pi / 2, -np.pi / 2, 61)
    first = 1 if half_twists % 2 == 0 else -1
    bend = np.array([long + .5 * np.cos(t), y + first * half * np.sin(t)])
    ax.fill(*bend, color=FACE if first > 0 else BACK, lw=0, zorder=1)
    ax.plot(*bend[:, :31], color=BLUE, lw=2.8, zorder=3, solid_capstyle="butt")
    ax.plot(*bend[:, 30:], color=ORANGE, lw=2.8, zorder=3, solid_capstyle="butt")
    for at, sign, color in ((.55, 1, BLUE), (.95, -1, ORANGE)):  # which way the currents run
        ax.add_patch(FancyArrowPatch((at - sign * .2, y + sign * half), (at + sign * .34, y + sign * half), arrowstyle="-|>", mutation_scale=17, lw=0, color=color, zorder=6))
    ax.add_patch(FancyArrowPatch((long + .5, y + first * .12), (long + .48, y - first * .26), arrowstyle="-|>", mutation_scale=17, lw=0, color=ORANGE, zorder=6))


def turned(ax):
    rows = ((4.3, 0, "a line, seen from the gaps", "up"), (2.15, 1, "time run backward at its end", "down"), (0, 2, "and once more: a full twist", "up, with\na minus"))
    for y, n, words, spin in rows:
        ribbon(ax, y, n)
        ax.text(0, y + .62, words, color=INK, fontsize=10, va="bottom")
        ax.text(5.72, y, spin, color=INK, fontsize=10, fontweight="bold", va="center", linespacing=1.3)
    ax.text(5.72, 4.3 + .62, "spin", color=SOFT, fontsize=10, va="bottom")
    ax.text(1.5, 4.3 + .36, "current out", color=SOFT, fontsize=9, va="top")
    ax.text(1.5, 4.3 - .36, "current back", color=SOFT, fontsize=9, va="bottom")
    frame(ax, (-.1, 7.35), (-.65, 5.4))


def walking(ax):
    """The strip seen end on. One wire stays put and the other steps over it."""
    for base, way in ((3.0, 1), (0, -1)):
        ax.add_patch(Rectangle((-.75, base - .62), 6.1, .5, facecolor=FACE, edgecolor="none"))
        ax.plot((-.75, 5.35), (base - .12,) * 2, color=RIM, lw=1.4)
        place = [0, 1] if way == 1 else [4, 3]
        order = [BLUE, ORANGE]
        for step in range(2):  # the wire at the back steps over the one in front
            a, stay = place[step % 2], place[(step + 1) % 2]
            b = a + 2 * way
            t = np.linspace(0, np.pi, 61)
            arc = np.array([stay - way * np.cos(t), base + 1.02 * np.sin(t)])
            ax.plot(*arc[:, 5:52], color=order[step % 2], lw=1.9, zorder=3)
            ax.add_patch(FancyArrowPatch(arc[:, 48], arc[:, 56], arrowstyle="-|>", mutation_scale=13, lw=0, color=order[step % 2], zorder=4))
            ax.add_patch(Circle((a, base), .15, facecolor="white", edgecolor=order[step % 2], lw=1.8, zorder=5))
            ax.text(stay, base + .76, "%d" % (step + 1), color=SOFT, fontsize=9, ha="center", va="center")
            place[step % 2] = b
        for at, color in zip(place, order):
            ax.add_patch(Circle((at, base), .17, facecolor=color, edgecolor="white", lw=1, zorder=6))
        ax.text(2.3, base + 1.22, "to the right: turned over clockwise" if way == 1 else "to the left: counterclockwise", color=INK, fontsize=10, ha="center", va="bottom")
        ax.text(-.6, base - .38, "voxel", color=SOFT, fontsize=9, va="center")
    ax.text(5.2, 3.42, "gap", color=SOFT, fontsize=9, va="center", ha="right")
    frame(ax, (-.8, 5.4), (-.7, 4.75))


def corners(ax):
    """Where the end has two states that running time backward exchanges, by the two conditions, with the places worked."""
    ax.add_patch(Rectangle((0, 0), 1, 1, facecolor=BLUE, alpha=.17, edgecolor="none", zorder=1))
    ax.axvline(1, color=RIM, lw=1.2, zorder=2)
    ax.axhline(1, color=RIM, lw=1.2, zorder=2)
    for d in [json.load(open(f)) for f in sorted(glob.glob(os.path.join(folder, "corners_*.json")))]:
        x, y = d["crossing_over_turning"], d["reversing_over_cut"]
        half = d["reads_same_backward"] > .9999 and d["backward_twice"] < -.9999
        assert half == (x < 1 and y < 1), d
        ax.plot(x, y, "o", ms=8.5, mfc=BLUE if half else "white", mec=BLUE if half else SOFT, mew=1.7, zorder=5)
    ax.plot(0, 0, "o", ms=8.5, color=BLUE, zorder=6, clip_on=False)
    for x, y, words, color in ((.46, .60, "two states\nat the end", INK), (1.52, .46, "all currents\nfrozen one\nway round", SOFT), (.5, 1.55, "all crossings\nfrozen to\none hand", SOFT), (1.52, 1.55, "nothing left\nat the end", SOFT)):
        ax.text(x, y, words, color=color, fontsize=10, ha="center", va="center", fontweight="bold" if color == INK else "normal", linespacing=1.3, zorder=4)
    ax.annotate("40 random\nadditions", (.03, .03), (.16, .23), color=SOFT, fontsize=9, va="center", linespacing=1.2, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9))
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_aspect("equal")
    ax.set_xticks((1,))
    ax.set_yticks((1,))
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    for at, words in ((.0, "limp strip"), (2, "stiff strip")):
        ax.text(at, -.17, words, color=INK, fontsize=9, ha="left" if at == 0 else "right", va="top")
        ax.text(-.17, at, words.replace("limp strip", "whole wires").replace("stiff strip", "cut wires"), color=INK, fontsize=9, rotation=90, ha="right", va="bottom" if at == 0 else "top")
    ax.text(1, -.36, "cost of a crossing / strength of turning over", color=SOFT, fontsize=9, ha="center", va="top")
    ax.text(-.36, 1, "reversing in place / cost of a cut", color=SOFT, fontsize=9, rotation=90, ha="right", va="center")


shows = [(turned, "Time run backward swaps the two\ncurrents, as turning over does", "Twice is one full twist. By the rule that is\nthere already, that counts minus."),
         (walking, "The end walks: one wire\nsteps over the other", "The strip seen end on. The way it turns over goes\nwith the way it moves: spin tied to motion."),
         (corners, "It takes a limp strip\nwith whole wires", "Circles: the places worked. Filled: two states\nthat nothing small can part.")]
fig = plt.figure(figsize=(12.6, 5.0), dpi=170, facecolor="white")
for n, (draw, head, foot) in enumerate(shows):
    left = .012 + .335 * n
    draw(fig.add_axes((left, .155, .305, .67) if n < 2 else (left + .045, .255, .25, .57)))
    fig.text(left, .975, head, color=INK, fontsize=11.5, fontweight="bold", va="top", linespacing=1.3)
    fig.text(left, .105, foot, color=SOFT, fontsize=9.8, va="top", linespacing=1.4)
fig.savefig(os.path.join(folder, "go_and_return.png"), facecolor="white", bbox_inches="tight", pad_inches=.12)
