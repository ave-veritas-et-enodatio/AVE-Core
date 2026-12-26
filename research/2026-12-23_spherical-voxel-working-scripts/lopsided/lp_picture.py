"""The picture of the result: three things that could make the vacuum's filling lopsided, and what each of them picks.

Reads the outputs of lp_far, lp_rest, lp_room and lp_updown. Writes what_picks_the_filling.png."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

import lp_common as lp

INK, SOFT, REST, PALE = "#191919", "#666666", "#9aa7b4", "#e3e8ed"
WINS, RIGHT = "#257de0", "#f47230"
OUT = lp.HERE / "out"
read = lambda f: json.loads((OUT / f).read_text())
E = "energy, steps a voxel"


def bars(ax, rows, full, unit):
    """One bar for each filling: name, value, color, is it the winner."""
    ax.set_xlim(0, 1.0), ax.set_ylim(-.2, 2.9), ax.axis("off")
    for k, (name, v, col, won) in enumerate(rows):
        y = (2 - k) * .98
        ax.text(0, y + .62, name, fontsize=11.2, weight="bold" if won else "normal", va="center")
        ax.add_patch(Rectangle((0, y), max(v / full * .74, .004), .36, color=col, lw=0))
        ax.text(max(v / full * .74, .004) + .02, y + .18, unit(v), va="center", fontsize=11)
        ax.plot([0, 0], [y - .07, y + .43], color=REST, lw=1.2)


def main():
    shared = {"quad": -read("far_dear_1.3_4_image.json")["image"][E], "right": -read("far_dear_1.3_4_right.json")["right"][E],
              "plain": -read("far_dear_1.3_4_like.json")["like"][E]}
    turn = {"arrow": -read("far_turning_14_4_anything.json")["anything"][E], "right": -read("far_turning_14_4_right.json")["right"][E]}
    room = [v for f in OUT.glob("room_*.json") if not any(w in f.name for w in ("bare", "kinds", "uneven")) for q, v in read(f.name).items() if q.startswith("price 6.50")]
    rest = read("rest_quadrature.json")
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK})
    fig = plt.figure(figsize=(13.2, 6.3), dpi=160, facecolor="white")
    fig.text(0.02, 0.935, "None of three causes picks the filling that gives electron and positron the measured sign", fontsize=15, weight="bold")
    heads = [("1. A part both wires share", "pulls hard enough, but picks another one"), ("2. Limited room in a voxel", "does not ask for a sign, but is too weak"),
             ("3. A voxel that turns along", "favors lopsided ones, but one with a direction")]
    for c, (a, b) in enumerate(heads):
        x = 0.02 + c * 0.333
        fig.text(x, 0.845, a, fontsize=13, weight="bold")
        fig.text(x, 0.8, b, fontsize=10.8, color=SOFT)
        if c:
            fig.add_artist(plt.Line2D([x - 0.014] * 2, [0.05, 0.87], color="#dddddd", lw=1))
    say = lambda v: "%.2f" % v if v >= .05 else "%.3f" % v
    ax = fig.add_axes([0.02, 0.36, 0.29, 0.4])
    bars(ax, [("in quadrature with the electron's weight", shared["quad"], WINS, True), ("plain: wrong sign", shared["plain"], REST, False), ("lopsided: right sign", shared["right"], RIGHT, False)], shared["quad"], say)
    # the triangle of weights
    w0, w1 = rest["0.000"]["weight, steps"], rest["as it settles"]["weight, steps"]
    up = np.sqrt(w1 ** 2 - w0 ** 2)
    ax = fig.add_axes([0.02, 0.05, 0.29, 0.28])
    s = 3.6 / w1
    ax.set_xlim(0, 10), ax.set_ylim(-.95, 10 * (.28 * 6.3) / (.29 * 13.2) - .95), ax.axis("off"), ax.set_aspect("equal")
    ax.plot([0.1, 0.1 + w0 * s], [0, 0], color=INK, lw=2.2, solid_capstyle="round")
    ax.plot([0.1 + w0 * s] * 2, [0, up * s], color=WINS, lw=2.2, solid_capstyle="round")
    ax.plot([0.1, 0.1 + w0 * s], [0, up * s], color=INK, lw=2.2, ls=(0, (4, 2)))
    ax.text(0.1 + w0 * s / 2, -.55, "own weight", ha="center", fontsize=10.2, color=SOFT)
    ax.text(0.1 + w0 * s + .2, up * s / 2, "filling", va="center", fontsize=10.2, color=SOFT)
    ax.text(4.35, 1.05, "They add like R and X,\nso the electron only\ngets heavier.", fontsize=10.8, va="center", linespacing=1.45)

    ax = fig.add_axes([0.353, 0.36, 0.29, 0.4])
    ax.set_xlim(0, 1.0), ax.set_ylim(-.2, 2.9), ax.axis("off")
    ax.text(0, 1.96 + .62, "what a filling takes", fontsize=11.2, va="center")
    ax.add_patch(Rectangle((0, 1.96), .74, .36, fc=PALE, ec=REST, lw=1.2))
    ax.text(.76, 2.14, "1", va="center", fontsize=11)
    ax.text(0, .98 + .62, "what limited room brings", fontsize=11.2, weight="bold", va="center")
    ax.add_patch(Rectangle((0, .98), min(room) * .74, .36, color=WINS, lw=0))
    ax.add_patch(Rectangle((min(room) * .74, .98), (max(room) - min(room)) * .74, .36, color="#92bef0", lw=0))
    ax.text(max(room) * .74 + .02, 1.16, "%.2f to %.2f" % (min(room), max(room)), va="center", fontsize=11)
    ax.plot([0, 0], [.91, 1.41], color=REST, lw=1.2)
    fig.text(0.353, 0.215, "On seven foams, at the price where an electron\nwould be light, and even for a push without limit:\ntwo ends that push hard just go round each other.\nIt would be enough if an end cost a third less, but\nthere it too picks one that points one way.", fontsize=10.8, va="center", linespacing=1.45)

    ax = fig.add_axes([0.686, 0.36, 0.29, 0.4])
    bars(ax, [("lopsided and pointing one way", turn["arrow"], WINS, True), ("lopsided, pointing nowhere: right sign", turn["right"], RIGHT, False)], turn["arrow"], say)
    fig.text(0.686, 0.225, "The vacuum would then have a direction, which\nis measured not to be. The right sign also has a\ntwin a quarter beat late that is as good, to six\nparts in a thousand.", fontsize=10.8, va="center", linespacing=1.45)
    fig.text(0.02, 0.012, "Bars in 1 and 3: what the vacuum gains by each filling, in steps a voxel, ordered foam. One step is one hop, 452 J for voxels of 3.5e-29 m, or 5 hops if the electron is to run as fast as light.", fontsize=9.8, color=SOFT)
    fig.savefig(lp.HERE / "what_picks_the_filling.png")
    print("shared", shared, "turning", turn, "room", min(room), max(room), len(room), "weights", w0, w1)


main()
