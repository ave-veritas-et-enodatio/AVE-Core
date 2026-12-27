"""What one wall of a foam brings by its number of sides, and how far the next best way to count lies above the flip rule on five nets. Writes
the_flip_rule_wins_whatever_the_walls.png from the stored runs of co_five.py and co_signs.py. Usage: co_five_picture.py [folder to write to]"""
import contextlib
import io
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from co_common import HERE, OUT, load
from co_picture import BLUE, INK, ORANGE, PALE, RIM, SOFT
from co_table import JOULE, five, summed

PRICE = 3.


def older(net, squares, low, ring, many, walls):
    """Leads on the nets of section 9CX: by all pieces up to five seams, and by the last three steps. The lower one of the two ways to step a positron.
    Those sums stop before the rings of six, so what one brings comes to it, as many times as there are rings for each corner."""
    direct, end = [], []
    for other in (False, True):
        rows = [r for f in sorted(OUT.glob(f"signs_pieces_{net}_p-p_5_*.json")) if f.name.endswith("_other.json") == other for r in load(f.name)]
        run = min((summed(rows, f"{PRICE:g}{s}")[:, 0] for s in squares), key=lambda r: r[-1])
        a, b, six = run[-2] - run[-3], run[-1] - run[-2], many * walls[ring, PRICE, "+-+", -1 if other else 1, False]
        direct.append(run[-1] + six - low), end.append(run[-1] - b * b / (b - a) + six - low)
    return min(direct), min(end)


def leads():
    exact = {(r["net"], r["price"]): r["level"][-1] for f in OUT.glob("signs_exact_*.json") for r in load(f.name)}
    ways = [(way, m) for way in ("+-+", "--+", "+--") for m in (1, -1)]
    whole = min(r["level"] for f in OUT.glob("signs_ends_whole_*.json") for r in load(f.name)) - min(r["exclude"] for f in OUT.glob("flip_gate_whole_.75_3_*.json") for r in load(f.name))
    direct = lambda five_, w, m: min(v for k, v in five_["lead"].items() if k[:4] == (w, m, False, PRICE))
    with contextlib.redirect_stdout(io.StringIO()):
        got = five()
    return got, [("three-sided walls only", "smallest whole foam", (whole, whole)),
                 ("rings of six only", "net of four ports", older("ports", "+", exact["ports", PRICE], "chair", 2, got["walls"])),
                 ("four- and six-sided", "Kelvin's foam", older("kelvin", "+-", exact["kelvin", PRICE], 6, 2 / 3, got["walls"])),
                 ("five-sided walls only", "on a closed space", (min(direct(got, *w) for w in ways), min(got["ends"][("five", *w, False, PRICE)] for w in ways))),
                 ("eight in nine five-sided", "Weaire and Phelan's", (min(got["real"][PRICE, m] for m in (1, -1)), min(got["ends"]["real", "+-+", m, False, PRICE] for m in (1, -1))))]


def bare(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.tick_params(colors=SOFT, length=0), ax.grid(axis="y", color=PALE, lw=1), ax.set_axisbelow(True)


if __name__ == "__main__":
    got, nets = leads()
    fig = plt.figure(figsize=(11.6, 5.4), dpi=200)
    fig.text(.045, .945, "The flip rule wins whatever the walls", fontsize=15, fontweight="bold", color=INK, va="center")
    ax = fig.add_axes([.075, .245, .32, .55])
    fig.text(.045, .87, "What one flat wall alone saves the vacuum, J", color=INK, fontsize=11, va="center")
    for k, n in enumerate((3, 4, 5, 6)):
        ours = -got["walls"][n, PRICE, "---", 1, False] * JOULE
        next_ = -min(got["walls"][n, PRICE, "+-+", m, False] for m in (1, -1)) * JOULE
        for x, y, c in ((k - .2, ours, BLUE), (k + .2, next_, ORANGE)):
            ax.bar(x, y, .36, color=c, zorder=3)
            ax.text(x, y + 6, f"{y:.0f}", ha="center", va="bottom", color=INK, fontsize=9.5)
    ax.set_xticks(range(4), ["3 sides", "4", "5", "6 sides"]), ax.set_ylim(0, 400), ax.set_yticks([0, 100, 200, 300, 400])
    bare(ax)
    for y, c, words in ((.93, BLUE, "flip rule: never two in one place"), (.85, ORANGE, "the next best way to count")):
        ax.scatter([.36], [y], s=70, marker="s", color=c, transform=ax.transAxes, clip_on=False, zorder=5)
        ax.text(.4, y, words, transform=ax.transAxes, va="center", color=INK, fontsize=9.5)
    ax = fig.add_axes([.475, .245, .505, .55])
    fig.text(.445, .87, "The whole vacuum: how far the next best way lies above the flip rule, J", color=INK, fontsize=11, va="center")
    for k, (name, below, (a, b)) in enumerate(nets):
        lo, hi = sorted((a * JOULE, b * JOULE))
        ax.plot([k - .32, k + .32], [0, 0], color=BLUE, lw=6, solid_capstyle="butt", zorder=4)
        ax.fill_between([k - .32, k + .32], lo, max(hi, lo + 5), color=ORANGE, lw=0, zorder=4)
        ax.annotate("", (k, lo - 4), (k, 8), arrowprops=dict(arrowstyle="-", color=RIM, lw=1.4), zorder=2)
        ax.text(k, max(hi, lo + 5) + 9, f"{lo:.0f}" if hi - lo < 1 else f"{lo:.0f} to {hi:.0f}", ha="center", va="bottom", color=INK, fontsize=10, fontweight="bold",
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=3)
        ax.text(k, -.075, name.replace(" walls only", "\nwalls only").replace(" only", " only").replace("eight in nine five-sided", "mostly\nfive-sided").replace("rings of six only", "rings of six\nonly").replace("four- and six-sided", "four- and\nsix-sided"),
                transform=ax.get_xaxis_transform(), ha="center", va="top", color=INK, fontsize=9.5)
        ax.text(k, -.205, below, transform=ax.get_xaxis_transform(), ha="center", va="top", color=SOFT, fontsize=8.5)
    ax.set_xticks([]), ax.set_xlim(-.5, 4.5), ax.set_ylim(-14, 450), ax.set_yticks([0, 100, 200, 300, 400])
    bare(ax)
    fig.text(.045, .03, "Each corner and kind of particle, a voxel distance of 3.5e-29 m, a pair costs 1,769 J, step 0.75, price 3. A range: with the sum over pieces cut off at the last one, and run on to its end.",
             color=SOFT, fontsize=8.2, va="center")
    fig.savefig(Path(sys.argv[1] if len(sys.argv) > 1 else HERE) / "the_flip_rule_wins_whatever_the_walls.png", facecolor="white")
    print([(name, round(a * JOULE), round(b * JOULE)) for name, _, (a, b) in nets])
