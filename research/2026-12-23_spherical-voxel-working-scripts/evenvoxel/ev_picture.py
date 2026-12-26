"""One picture of the result: a voxel that only counts, and what two more half units may cost it before the electron no longer runs free.

Usage: ev_picture.py            reads cost_*.json and flywheel_*.json in out/ (or in EV_OUT), writes a_voxel_that_counts.png beside this script
The gray band runs, for each number of kinds, from the lowest to the highest of the values found: walls alike or by area, a fixed price or a
flywheel, and for the electron alone also the three foams without order.
"""
import json
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import NullLocator

from ev_common import OUT

INK, SOFT, FAINT, GRAY = "#191919", "#5f5f5f", "#d9d9d9", "#dcdcdc"
BLUE, ORANGE, TINT = "#257de0", "#f47230", "#e9f2fc"


def band():
    out = defaultdict(list)
    for p in [*OUT.glob("cost_*.json"), *OUT.glob("flywheel_*.json")]:
        for x in json.loads(p.read_text()):
            if "rule" in x:
                out[x["kinds"]].append(x["joule"])
    return {k: (min(v), max(v)) for k, v in sorted(out.items())}


def voxel(ax, x, y, lit, electron, size=.62):
    """A cut through a voxel: six walls, the lit ones with a half unit on the voxel's own side."""
    a = np.pi / 6 + np.pi / 3 * np.arange(7)
    c = np.c_[x + size * np.cos(a), y + size * np.sin(a)]
    for k in range(6):
        on = k in lit
        ax.plot(*c[k:k + 2].T, color=ORANGE if on else "#a9a9a9", lw=5 if on else 1.8, solid_capstyle="round", zorder=4 if on else 3)
        if on:
            m = c[k:k + 2].mean(0)
            ax.plot(*(m + (np.array([x, y]) - m) * .27), "o", ms=8.5, color=ORANGE, mec="white", mew=1.2, zorder=6)
    if electron:
        ax.plot(x, y, "o", ms=15, color=BLUE, mec="white", mew=1.5, zorder=6)
        ax.text(x, y - .012, "e", color="white", fontsize=11, weight="bold", ha="center", va="center", zorder=7)


def main():
    rows = band()
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig = plt.figure(figsize=(11, 7.6), dpi=150)
    left, ax = fig.add_axes([.03, .045, .34, .69]), fig.add_axes([.44, .125, .515, .61])
    left.set_xlim(0, 3.9), left.set_ylim(0, 7.1), left.set_aspect("equal", anchor="SW"), left.axis("off")
    for x, words, unit in ((.03, "What a voxel has to do: count", ""), (.392, "What two more may cost it", "in joules, for a voxel 3.5 × 10⁻²⁹ m wide")):
        t = fig.text(x, .786, words, fontsize=13, weight="bold", color=INK, va="center")
        fig.canvas.draw()
        fig.text(t.get_window_extent().x1 / fig.bbox.width + .012, .7855, unit, fontsize=11.5, color=SOFT, va="center")
    for y, lit, e, big, small in ((6.2, (0, 3), False, "Two half units", "fits"), (4.1, (3,), True, "One, and the\nelectron’s own", "fits as well"),
                                  (1.95, (0, 2, 4), False, "Three", "can’t be")):
        voxel(left, .72, y, lit, e)
        n = big.count("\n")
        left.text(1.55, y + .2 + .12 * n, big, fontsize=12.5, color=INK, va="center", linespacing=1.3)
        left.text(1.55, y - .2 - .17 * n, small, fontsize=12, color=SOFT, va="center")
    left.plot([.3, 1.14], [1.53, 2.37], color=INK, lw=2.2, zorder=8), left.plot([.3, 1.14], [2.37, 1.53], color=INK, lw=2.2, zorder=8)
    left.text(.08, .55, "Orange: a wall that an electron has crossed,\nwith a half unit left on each of its two sides", fontsize=10.5, color=SOFT, va="center", linespacing=1.45)

    k = np.array(list(rows))
    low, high = np.array(list(rows.values())).T
    at = np.geomspace(1, 24, 200)
    curve = lambda v: np.exp(np.interp(np.log(at), np.log(k), np.log(v)))
    ax.fill_between(at, 8, curve(low), color=TINT, lw=0, zorder=1)
    ax.fill_between(at, curve(low), curve(high), color=GRAY, lw=0, zorder=2)
    for v in (low, high):
        ax.plot(k, v, "o", ms=6, color=SOFT, mec="white", mew=1, zorder=5, clip_on=False)
    ax.set_xscale("log"), ax.set_yscale("log")
    ax.set_xlim(1, 24), ax.set_ylim(8, 4000)
    ax.xaxis.set_minor_locator(NullLocator()), ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xticks([1, 2, 4, 8, 24], ["the electron\nalone", "2", "4", "8", "all 24\nknown"])
    ax.set_yticks([10, 30, 100, 300, 1000, 3000], ["10", "30", "100", "300", "1,000", "3,000"])
    ax.set_xlabel("Kinds of particle that help to keep the vacuum full of footprints", fontsize=12, color=SOFT, labelpad=9)
    ax.tick_params(colors=SOFT, labelsize=11.5, length=0, pad=8)
    ax.grid(axis="y", color=FAINT, lw=.6), ax.set_axisbelow("line")
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(FAINT)
    ax.text(6.4, 38, "the electron runs free", fontsize=13, color=BLUE, weight="bold", ha="center")
    ax.text(2.35, 700, "it drags its trail along", fontsize=13, color=INK, weight="bold", ha="center")
    ax.annotate("%.0f to %.0f J" % rows[1.], (1.03, rows[1.][0] * .95), (1.16, 12.2), fontsize=12, color=INK, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    n = max(rows)
    ax.annotate("some %s to %s J" % tuple(format(int(round(x, -1)), ",") for x in rows[n]), (23.5, rows[n][1] * 1.06), (22.5, 2450), fontsize=12, color=INK, ha="right", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    head = fig.text(.03, .948, "A voxel doesn’t have to be a flywheel. It is enough that it counts", fontsize=17.5, weight="bold", color=INK, va="center")
    sub = fig.text(.03, .876, "If a voxel takes half units only in twos and they cost it nothing, the electron runs free exactly, with no other particle’s help.\n"
                   "If two more cost it something, the vacuum can still stay full of footprints, up to the gray band.", fontsize=11.8, color=SOFT, va="center", linespacing=1.5)
    fig.canvas.draw()
    for t in (head, sub):
        assert t.get_window_extent().x1 < .985 * fig.bbox.width, ("too wide", t.get_text())
    fig.savefig(Path(__file__).resolve().parent / "a_voxel_that_counts.png", facecolor="white")
    print({a: tuple(round(x) for x in b) for a, b in rows.items()})


if __name__ == "__main__":
    main()
