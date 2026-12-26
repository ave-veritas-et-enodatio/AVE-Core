"""One picture of the result: by how much the footprints win, against the weight at a voxel's rim, in the worst case.

Usage: fw_picture.py [folder]     reads weight_*_ring_*_24.json and weight_*_stiff_*_24.json there (out/ by default), writes weight_of_a_voxel.png
The lines are for the stiffest rim that relativity allows, the dearest to turn at every weight. The gray region is by how much the two ways of
adding up differ, the larger of the values for both sorts of walls.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import PchipInterpolator

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "out"
INK, SOFT, FAINT, GRAY = "#191919", "#5f5f5f", "#d9d9d9", "#e6e6e6"
BLUE, ORANGE = "#257de0", "#f47230"
WAVES = 12.4 * 2 / 3                                    # what the known waves bring, spread over a round skin, counted at the rim


def rows(w):
    get = lambda p: json.loads(p.read_text())[0]
    out = {r["x"]: r for r in map(get, OUT.glob("weight_%s_stiff_*_24.json" % w))}
    out[0.] = get(OUT / ("weight_%s_ring_0_24.json" % w))
    return [out[x] for x in sorted(out)]


def main():
    x = np.linspace(0, 10, 500)
    curve = lambda r, f: PchipInterpolator([a["x"] for a in r], [f(a) for a in r])(x)
    table = {w: rows(w) for w in ("alike", "area")}
    lead = {w: curve(r, lambda a: a["margin_J"]) for w, r in table.items()}
    gray = np.max([curve(r, lambda a: a["ways_differ"] * a["margin_J"] / a["margin"]) for r in table.values()], axis=0)
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(11, 7.6), dpi=150)
    fig.subplots_adjust(left=.095, right=.965, bottom=.115, top=.775)
    ax.fill_between(x, 0, gray, color=GRAY, lw=0, zorder=1)
    for w, color in (("alike", BLUE), ("area", ORANGE)):
        ax.plot(x, lead[w], color=color, lw=2.8, zorder=4, solid_capstyle="round")
        ax.plot([0], [lead[w][0]], "o", ms=9.5, color=color, mec="white", mew=1.8, zorder=6, clip_on=False)
    at = lambda w, a: float(np.interp(a, x, lead[w]))
    say = lambda a, b, s, **k: ax.text(a, b, s, **{**dict(fontsize=12.5, color=INK, ha="left", va="center", linespacing=1.45, zorder=7), **k})
    say(3.35, at("area", 3.35) + 58, "walls that hold by their area", ha="right")
    say(3.75, at("alike", 3.75) - 62, "walls all alike")
    say(.3, 58, "too close to call", color=SOFT, fontsize=12)
    ax.plot([WAVES] * 2, [0, 1140], color=SOFT, lw=1.1, ls=(0, (2, 3)), zorder=2)
    say(WAVES - .14, 330, "what the known waves alone\nwould make a voxel weigh", color=SOFT, ha="right", fontsize=12)
    say(.3, 1040, "no weight at all: a turn costs\nthe most that light’s speed allows", color=SOFT, fontsize=12)
    ax.plot([.12, .12], [at("area", 0) + 45, 1075], color=SOFT, lw=1, zorder=5)
    ax.set_xlim(0, 10), ax.set_ylim(0, 1200)
    ax.set_xticks([0, 2, 4, 6, 8, 10])
    ax.set_yticks([0, 200, 400, 600, 800, 1000, 1200], ["0", "200", "400", "600", "800", "1,000", "1,200"])
    ax.set_xlabel("Weight at a voxel’s rim, in its own beats  (one beat is 903 J if a voxel is 3.5 × 10⁻²⁹ m wide)", fontsize=12.5, color=SOFT, labelpad=9)
    ax.set_ylabel("How much the footprints win by, joules a voxel", fontsize=12.5, color=SOFT, labelpad=8)
    ax.tick_params(colors=SOFT, labelsize=11.5, length=0, pad=8)
    ax.grid(axis="y", color=FAINT, lw=.6, zorder=0)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(FAINT)
    head = fig.text(.03, .948, "How heavy must a voxel be for the electron to run free?", fontsize=18, weight="bold", color=INK, va="center")
    sub = fig.text(.03, .861, "An electron runs free only if the 24 known kinds of particle keep the vacuum full of footprints, and for that voxels have\n"
                   "to turn. Light’s speed caps what a turn can cost. Weight at a voxel’s rim brings it down, as in a heavier flywheel.", fontsize=12.2, color=SOFT, va="center", linespacing=1.5)
    fig.canvas.draw()
    for t in (head, sub):
        assert t.get_window_extent().x1 < .985 * fig.bbox.width, ("too wide", t.get_text())
    fig.savefig(HERE / "weight_of_a_voxel.png", facecolor="white")
    print("the lead passes the gray region at, in beats at the rim:", {w: round(float(x[np.argmax(lead[w] > gray)]), 2) for w in lead})


if __name__ == "__main__":
    main()
