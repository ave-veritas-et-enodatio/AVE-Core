"""One picture of the result: the weight at rest against the price of an end, for a row of voxels and for two ends at once.
Reads out/rest.json, writes one_knob.png. The row's line is that of Q2082 (row-end/): it comes down to nought at one price."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import pm_common as pm

INK, SOFT, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
ROW, TWO = "#257de0", "#f47230"


def main():
    data = json.loads((pm.OUT / "rest.json").read_text())
    left = sorted(d["the same in J at 3.5e-29 m"] for d in data.values() if "the same in J at 3.5e-29 m" in d)
    x = np.linspace(-15000, 15000, 1201)
    plt.rcParams.update({"font.family": "DejaVu Sans"})
    fig = plt.figure(figsize=(10.4, 6.0), dpi=180, facecolor="white")
    ax = fig.add_axes([.085, .135, .885, .675])
    ax.fill_between(x, np.hypot(x, left[0]), np.hypot(x, left[-1]), color=TWO, alpha=.12, lw=0)
    for r in left:
        ax.plot(x, np.hypot(x, r), color=TWO, lw=1.1, alpha=.75, solid_capstyle="round")
    ax.plot(x, abs(x), color=ROW, lw=3, solid_capstyle="round", zorder=5)
    ax.plot(0, 0, "o", ms=11, color=ROW, mec="white", mew=2, zorder=6, clip_on=False)
    ax.annotate("Row of voxels: down to nothing\nat one price. That is where\nan electron can sit.", (350, 80), (4400, 1950), fontsize=11.5, color=INK, va="center", linespacing=1.4,
                arrowprops={"arrowstyle": "-", "color": SOFT, "lw": 1, "shrinkA": 4, "shrinkB": 6})
    ax.text(0, 9100, "Two ends at once: at least\n%s J are left at any price,\nin all %d cases of this kind" % (format(round(left[0], -2), ",.0f"), len(left)), fontsize=11.5, color=INK, ha="center", va="center",
            linespacing=1.4, bbox={"boxstyle": "round,pad=.35", "fc": "white", "ec": "none", "alpha": .88}, zorder=7)
    ax.set_xlim(-15000, 15000), ax.set_ylim(0, 16000)
    ax.set_xticks([-10000, 0, 10000], ["10,000 J too low", "the price is just what\nits moves win back", "10,000 J too high"])
    ax.set_yticks([0, 5000, 10000, 15000], ["0", "5,000", "10,000", "15,000 J"])
    ax.grid(axis="y", color=GRID, lw=.8), ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(length=0, labelsize=10.5, labelcolor=SOFT)
    fig.text(.03, .945, "One knob, the price of an end, can make a row of voxels light. It can't do that for two ends at once.", fontsize=12.6, weight="bold", color=INK, va="center")
    fig.text(.03, .885, "What an electron at rest would weigh, with voxels 3.5e-29 m apart and pairs that let it run as fast as light. A real one: 0.000 000 000 000 08 J.", fontsize=10, color=SOFT, va="center")
    fig.savefig(pm.HERE / "one_knob.png")


if __name__ == "__main__":
    main()
