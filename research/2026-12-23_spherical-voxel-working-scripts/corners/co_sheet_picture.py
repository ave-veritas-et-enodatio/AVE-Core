"""One picture for question 157v (section 9MI). one_small_part_meets_every_limit_at_a_corner.png: four prices of the part at a corner, each with the range that works, its two ends and the values tried,
in kilojoules for voxels 1e-31 m apart, one kind of particle. The ranges are those of the result note's section 2.
Usage: co_sheet_picture.py [folder to write to]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from co_common import HERE
from co_picture import BLUE, INK, PALE, RIM, SOFT
from co_sheet import FINE, PAIR_J, WIDE, WORK

KJ = PAIR_J * WIDE / FINE / 1e3                                  # one pair in kJ at 1e-31 m
FIRST = .1                                                      # the first half unit's price that was tried most, pairs
ROWS = [                                                        # name, what it is, least, most, tried (pairs), what goes wrong below, above; a remark under the bar
    ("The bonds' twist", "one full turn", .040, 620 / PAIR_J, WORK["T"], "it can't start\nby itself", "electrons\ncan't run free", ""),
    ("The first half unit", "of turning", .065, .12, FIRST, "it sticks\none gear too high", "it never\nwinds up", ""),
    ("A lit seam", "one footprint", None, 60 / PAIR_J, WORK["y"], "", "electrons\ncan't run free", "as little as you like, but not nothing"),
    ("A port's give", "a third of a turn", None, .0078 / 2, WORK["kappa"] / 2, "", "it never\nwinds up", "the less the better"),
]


def draw(folder):
    fig = plt.figure(figsize=(9.6, 6.1), dpi=200)
    ax = fig.add_axes([.245, .135, .715, .665])
    fig.text(.03, .945, "One small part at each corner can meet every limit found so far", fontsize=15.5, fontweight="bold", color=INK, va="center")
    fig.text(.03, .888, "A small body on bonds that remember a twist. Bar: what each step may cost and still work. Dot: the price tried", fontsize=11, color=SOFT, va="center")
    low, high = .6, 800
    ax.set_xscale("log"), ax.set_xlim(low, high), ax.set_ylim(-.62, len(ROWS) - .38)
    for x in (1, 10, 100):
        ax.axvline(x, color=PALE, lw=1.2, zorder=0)
    clear = dict(facecolor="white", edgecolor="none", pad=1.5)          # so that no line of the grid runs through a word
    for i, (name, what, least, most, chosen, under, over, remark) in enumerate(ROWS):
        y = len(ROWS) - 1 - i
        a, b = (least * KJ if least else low), most * KJ
        ax.plot([a, b], [y, y], color=BLUE, lw=17, solid_capstyle="butt", zorder=1, alpha=.35)
        if remark:
            ax.text(low * 1.06, y - .30, remark, fontsize=9, color=SOFT, ha="left", va="center", bbox=clear)
        ax.plot([chosen * KJ], [y], "o", ms=11, color=INK, mec="white", mew=2, zorder=5)
        if under:
            ax.text(a / 1.12, y, under, fontsize=9.5, color=INK, ha="right", va="center", linespacing=1.25, bbox=clear)
        ax.text(b * 1.12, y, over, fontsize=9.5, color=INK, ha="left", va="center", linespacing=1.25, bbox=clear)
        fig.text(.03, .135 + .665 * (y + .62 + .10) / (len(ROWS) + .24), name, fontsize=12, fontweight="bold", color=INK, va="center")
        fig.text(.03, .135 + .665 * (y + .62 - .16) / (len(ROWS) + .24), what, fontsize=10, color=SOFT, va="center")
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(RIM)
    ax.set_yticks([]), ax.set_xticks([1, 10, 100], ["1 kJ", "10 kJ", "100 kJ"], fontsize=10, color=SOFT)
    ax.tick_params(axis="x", which="both", length=0)
    fig.text(.03, .038, "Worked out on paper for voxels 1e-31 m apart and the electron's kind alone; all joules go as one over the voxel distance.\n"
             "Not in the picture: never two alike at one corner. That is still put in.", fontsize=9, color=SOFT, va="center", linespacing=1.4)
    fig.savefig(Path(folder) / "one_small_part_meets_every_limit_at_a_corner.png", facecolor="white")


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else HERE)
