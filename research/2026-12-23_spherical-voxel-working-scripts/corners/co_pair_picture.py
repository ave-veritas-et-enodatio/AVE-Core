"""How dear two alike ends at one corner would have to be, beside every price that is to be had. Writes a_mere_price_wont_do.png.
The range that is needed is the one of the independent check, 12 to 19 pairs, with any number of open pairs (co_pair.py rim, with one at a time, had said 9 to 21). All else is written in here with where it comes from.
Usage: co_pair_picture.py low high [folder to write to]      low, high: the needed cost in pairs"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from co_common import HERE
from co_picture import BLUE, INK, ORANGE, PALE, RIM, SOFT

JOULE = 1769.                                           # one pair at a voxel distance of 3.5e-29 m
ROWS = [("Two electrons a voxel apart", "their electric push", 7, 7),                                   # question 157h
        ("Two electrons at one corner", "their electric push, a tenth of a seam apart", 170, 170),
        ("One light electron, held at a corner", "before it spreads out", 5300, 5300),                  # price 3
        ("A whole voxel's film", "if the walls are liquid", 8900, 74000)]                               # section 9LB


if __name__ == "__main__":
    low, high = (round(float(x) * JOULE, -3) for x in sys.argv[1:3])
    where = Path(sys.argv[3]) if len(sys.argv) > 3 else HERE
    fig = plt.figure(figsize=(10.4, 4.7), dpi=200)
    fig.text(.045, .94, "Sharing a corner would have to cost about a hundred times what two electrons can pay, or more", fontsize=13.5, fontweight="bold", color=INK, va="center")
    fig.text(.045, .875, "Energy at one corner of the foam, J (each step is ten times the one before)", fontsize=10.5, color=SOFT, va="center")
    ax = fig.add_axes([.365, .17, .6, .64])
    ax.set_xscale("log"), ax.set_xlim(2, 200000), ax.set_ylim(-.6, len(ROWS) + .55)
    ax.axvspan(low, high, color=ORANGE, alpha=.13, lw=0, zorder=2.5)               # over the white behind the numbers
    for k, (name, below, a, b) in enumerate([*ROWS, ("What it would take", "for the vacuum to keep them apart", low, high)]):
        y, c = len(ROWS) - k, ORANGE if k == len(ROWS) else BLUE
        ax.plot([2, 200000], [y, y], color=PALE, lw=1, zorder=1)
        if b > a:
            ax.plot([a, b], [y, y], color=c, lw=7, solid_capstyle="round", zorder=3)
        else:
            ax.scatter([a], [y], s=95, color=c, edgecolor="white", linewidth=1.5, zorder=3)
        words = f"{a:,.0f}" if a == b else f"{a:,.0f} to {b:,.0f}"
        left = b > 30000                                # no room for the number on the right
        ax.text(a / 1.45 if left else b * 1.45, y, words, ha="right" if left else "left", va="center", fontsize=10.5, color=INK, fontweight="bold" if k == len(ROWS) else "normal",
                bbox=dict(facecolor="white", edgecolor="none", pad=2), zorder=2)
        ax.text(-.02, y + .13, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, color=INK, fontweight="bold" if k == len(ROWS) else "normal")
        ax.text(-.02, y - .2, below, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=8.8, color=SOFT)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(RIM), ax.set_yticks([])
    ax.set_xticks([10, 100, 1000, 10000, 100000], ["10", "100", "1,000", "10,000", "100,000"]), ax.minorticks_off(), ax.tick_params(colors=SOFT, length=0, labelsize=10)
    fig.text(.045, .045, "Calculated, not measured. Voxels 3.5e-29 m apart, the widest allowed. Smaller voxels raise every number by the same factor. Orange: a light electron, two endless nets.",
             fontsize=8.4, color=SOFT, va="center")
    fig.savefig(where / "a_mere_price_wont_do.png", facecolor="white")
