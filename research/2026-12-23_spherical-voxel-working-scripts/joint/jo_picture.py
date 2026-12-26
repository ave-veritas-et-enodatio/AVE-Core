"""The picture of the result: the half turn at a wall, the sign that a filling gives, and the price at which an end becomes light.

Reads the outputs of jo_walls, jo_sign and jo_speed. Writes joint_at_a_wall.png."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

import jo_common as jo

INK, SOFT, REST, PALE = "#191919", "#666666", "#9aa7b4", "#eef1f4"
TURN, NONE = "#f47230", "#257de0"
OUT = jo.HERE / "out"


def middle():
    """Middle wall of ten uneven foams: the part without a turn over the half turn, for a change of wires and for a cut."""
    rows = {}
    for f in ("walls_uneven_0_5.json", "walls_uneven_5_10.json"):
        rows.update(json.loads((OUT / f).read_text()))
    get = lambda q: np.array([r[q][1] for r in rows.values()])
    return get("change: part without a turn over the half turn").mean(), get("cut: part without a turn over the half turn").mean(), len(rows)


def main():
    change, cut, foams = middle()
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK})
    fig = plt.figure(figsize=(13.2, 6.2), dpi=130, facecolor="white")
    fig.text(0.02, 0.935, "Changing wires is half a turn at every wall, but the simplest filling gives the wrong sign", fontsize=15, weight="bold")
    heads = [("1. The turn: yes, exactly", "one step across a wall, uneven foams, middle wall"),
             ("2. The sign: wrong, unless lopsided", "electron and positron together, turned inside out"),
             ("3. The price: in reach, put in by hand", "the cost at which an end becomes weightless")]
    for c, (a, b) in enumerate(heads):
        x = 0.02 + c * 0.333
        fig.text(x, 0.845, a, fontsize=13, weight="bold")
        fig.text(x, 0.8, b, fontsize=10.8, color=SOFT)
        if c:
            fig.add_artist(plt.Line2D([x - 0.014] * 2, [0.05, 0.87], color="#dddddd", lw=1))

    # 1. bars
    ax = fig.add_axes([0.02, 0.2, 0.285, 0.55])
    ax.set_xlim(0, 1.32), ax.set_ylim(-.35, 8.6), ax.axis("off")
    for k, (name, t, n) in enumerate((("walks on in its wire", 0., 1.), ("changes wires", 1., change), ("the line is cut there", 1., cut))):
        y = 7.35 - 2.95 * k
        ax.text(0, y + .82, name, fontsize=11.5, weight="bold", va="center")
        for dy, val, col, lab in ((0., t, TURN, "half a turn"), (-.86, n, NONE, "no turn")):
            if val:
                ax.add_patch(Rectangle((0, y + dy - .32), val * .82, .64, color=col, lw=0))
            ax.plot([0, 0], [y + dy - .38, y + dy + .38], color=REST, lw=1.2)
            ax.text(val * .82 + .025, y + dy, ("%s, %.2f" % (lab, val) if 0 < val < 1 else lab if val else "no half turn at all"), va="center", fontsize=10.8)
    fig.text(0.02, 0.1, "Each against its larger part, which is set to one.\nThe half turn is about the line straight across the\nwall, at every wall of twelve foams.", fontsize=10.5, color=SOFT, va="center", linespacing=1.45)

    # 2. two fillings
    ax = fig.add_axes([0.35, 0.2, 0.29, 0.55])
    ax.set_xlim(0, 10), ax.set_ylim(0, 10 * (0.55 * 6.2) / (0.29 * 13.2)), ax.axis("off")
    for y0, name, far, said, mark in ((4.55, "Plain filling: its two ends in one\nplace, or one step apart", False, "look the SAME\ninside out,\nmeasured is\nOPPOSITE", "wrong sign, and no light electron"),
                                      (-.05, "Lopsided filling: ends two steps\napart, sign flips in a mirror", True, "look OPPOSITE\ninside out,\nas measured", "right sign, no clean count yet")):
        ax.text(0, y0 + 3.45, name, fontsize=10.8, va="center", linespacing=1.35)
        for cx in (1.05, 3.0):
            ax.add_patch(Circle((cx, y0 + 1.7), .95, fc=PALE, ec=REST, lw=2))
        a, b = ((0.85, y0 + 1.25), (3.25, y0 + 2.2)) if far else ((0.8, y0 + 1.7), (1.3, y0 + 1.7))
        if far:
            ax.plot(*zip(a, b), color=SOFT, lw=1.3, ls=(0, (3, 2)))
        ax.plot(*a, "o", ms=11, mfc="white", mec=INK, mew=2), ax.plot(*b, "o", ms=11, color=INK)
        ax.text(4.75, y0 + 1.7, said, fontsize=11, va="center", linespacing=1.4)
        ax.text(0, y0 + .18, mark, fontsize=10.8, weight="bold", va="center")
    fig.text(0.353, 0.1, "Open and full dots: the two opposite ends of what fills\nthe vacuum. An end changes wires by closing with one\nof them and leaving the other.", fontsize=10.5, color=SOFT, va="center", linespacing=1.45)

    # 3. price
    read = lambda f: json.loads((OUT / f).read_text())
    one = read("light_kelvin.json")["balances at rest from the top, opposite signs"][0][0]
    v = read("crossing_kelvin.json")["speed, hops times d"]
    uneven = np.array([[read("light_%s_%d_%d.json" % (w, k, n))["balance"], read("crossing_uneven_%d_%d.json" % (k, n))["speed, hops times d"]]
                       for w, n in (("uneven", 30), ("larger", 60)) for k in range(4)])
    then = uneven[:, 0] * 2 / uneven[:, 1]
    ax = fig.add_axes([0.69, 0.27, 0.29, 0.48])
    ax.set_xlim(0, 62), ax.set_ylim(0, 10)
    for q in ("top", "right", "left"):
        ax.spines[q].set_visible(False)
    ax.spines["bottom"].set_color(REST)
    ax.set_yticks([]), ax.set_xticks(range(0, 61, 10)), ax.tick_params(axis="x", color=REST, labelcolor=SOFT, labelsize=10.5)
    ax.set_xlabel("hops (one is 452 J for voxels of 3.5e-29 m)", fontsize=10.5, color=SOFT)
    ax.add_patch(Rectangle((28, 0), 13, 8.9, color="#e3e8ed", lw=0))
    ax.text(34.5, 9.45, "what an end costs", ha="center", va="center", fontsize=10.8)
    low, high = min(one, uneven[:, 0].min()), max(one, uneven[:, 0].max())
    for y, l, h, lab in ((7.0, low, high, "steps of one hop, far too slow"), (4.1, one * 2 / v, one * 2 / v, "as fast as light, ordered foam"), (1.2, then.min(), then.max(), "as fast as light, uneven foams")):
        ax.plot([0, l], [y, y], color=TURN, lw=2.2, solid_capstyle="round")
        ax.plot([l, h], [y, y], color=TURN, lw=7, solid_capstyle="round", zorder=3)
        ax.plot((l + h) / 2, y, "o", ms=11, color=TURN, mec="white", mew=1.5, zorder=4)
        ax.text(0.3, y + .5, lab + (": %.0f" % l if round(l) == round(h) else ": %.0f to %.0f" % (l, h)), va="bottom", fontsize=10.8)
    fig.text(0.69, 0.1, "How strong the steps are is put in. To weigh as\nlittle as an electron, cost and moves must match\nto one part in 2e17, and nothing here does that.", fontsize=10.5, color=SOFT, va="center", linespacing=1.45)
    fig.savefig(jo.HERE / "joint_at_a_wall.png")
    print("middle wall of %d uneven foams: %.3f and %.3f; Kelvin: balance %.3f hops, speed %.4f, as fast as light: strengths %.3f, balance %.2f" % (foams, change, cut, one, v, 2 / v, one * 2 / v))
    print("eight uneven foams: balance %.2f to %.2f, strengths %.2f to %.2f, balance then %.1f to %.1f" % (uneven[:, 0].min(), uneven[:, 0].max(), (2 / uneven[:, 1]).min(), (2 / uneven[:, 1]).max(), then.min(), then.max()))


main()
