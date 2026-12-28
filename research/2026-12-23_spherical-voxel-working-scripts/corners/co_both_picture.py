"""A new corner among finished ones, and how neighbors vote (question 157y). Writes a_corner_goes_along_with_its_neighbors.png.
Left: odd_deep_*.json and odd_finished_*.json of co_odd.py, one kind, a wide foam, all pairs. Right: both_among_*.json of co_both.py, 24 kinds.
One pair is 619 kJ at voxels of 1e-31 m. Timing: whether a crossing counts a quarter of a cycle.
Usage: co_both_picture.py [folder to write to]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from co_common import HERE, OUT, load
from co_picture import BLUE, INK, RIM, SOFT

ORANGE, PAIR = "#F47230", 619.


def ways():
    """For each rule the lower of plus and minus at each angle, over a finished corner that may change its signs as freely as the new one."""
    zero = load("odd_finished_kelvin_0_2_4_free.json")[0]["level"]
    rows = [x for f in OUT.glob("odd_deep_kelvin_*_0_2_*.json") for x in load(f.name)]
    out = {("q+", 120.): 0.}                            # both halves: a finished corner
    for x in rows:
        k = x["rule"], x["degrees"]
        out[k] = min(out.get(k, 9e9), (x["level"] - zero) * PAIR)
    return {r: sorted((d, E) for (q, d), E in out.items() if q == r) for r in ("q+", "n+")}


def hump():
    """The two ways angle by angle, straight lines between the angles that were worked, and where a corner that began without the quarter had better take it on."""
    keep, drop = (np.array(ways()[r]) for r in ("q+", "n+"))
    d = np.linspace(0, 120, 481)
    a, b = np.interp(d, *keep.T), np.interp(d, *drop.T)
    return d, a, b, d[np.argmax(a <= b)]


def votes():
    out = []
    for n in range(5):
        level = {w: load(f"both_among_{n}_24_{w}_0_0_0_-.5_18_0_10_20_30_40_50_60_90_120.json") for w in "+-"}
        at = lambda w, d: next(x["level"] for x in level[w] if x["degrees"] == d)
        out.append((at("-", 120) - at("+", 0)) * PAIR / 1000)
    return out


if __name__ == "__main__":
    where = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    fig = plt.figure(figsize=(10.4, 4.9), dpi=200)
    fig.text(.045, .945, "A new corner goes along with its neighbors", fontsize=13.5, fontweight="bold", color=INK, va="center")
    fig.text(.045, .885, "A corner is where four voxels meet. Finished: it follows the flip rule, which keeps two electrons apart. Plain: it doesn't yet.", fontsize=9.6, color=SOFT, va="center")
    left, right = fig.add_axes([.085, .215, .405, .485]), fig.add_axes([.605, .215, .36, .485])
    for ax, head, sub in ((left, "One kind of particle, all four neighbors finished", "kJ above a finished corner, in a wide foam"),
                          (right, "All 24 known kinds at once", "MJ it takes to finish the corner; below the line it finishes by itself")):
        ax.text(0, 1.2, head, transform=ax.transAxes, fontsize=11, fontweight="bold", color=INK)
        ax.text(0, 1.1, sub, transform=ax.transAxes, fontsize=9, color=SOFT)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(RIM)
        ax.tick_params(length=0, labelsize=9, colors=SOFT)
        ax.grid(axis="y", color=RIM, lw=.5, alpha=.5)
        ax.set_axisbelow(True)
    d, a, b, meet = hump()
    left.plot(d, a, color=BLUE, lw=2, zorder=3)
    left.plot(d[d <= meet], b[d <= meet], color=ORANGE, lw=2, zorder=3)
    left.plot([0, 0, 120], [a[0], b[0], a[-1]], ls="", marker="o", ms=8, mfc=INK, mec="white", mew=1.5, zorder=5, clip_on=False)
    left.set_xlim(-3, 126), left.set_ylim(0, 440), left.set_yticks([0, 100, 200, 300, 400]), left.set_xticks([0, 30, 60, 90, 120]), left.set_xticklabels(["0°", "30°", "60°", "90°", "120°"])
    left.set_xlabel("how far each of its ports has turned", fontsize=9, color=SOFT)
    left.text(44, a[np.searchsorted(d, 44)] + 30, "if it keeps its neighbors' timing:\ndownhill all the way", fontsize=9, color=INK, va="bottom", linespacing=1.35)
    left.text(3, b[0] - 24, f"if it may start\nwith its own timing:\na low hump, some {round(max(b[d <= meet]) - b[0], -1):.0f} kJ", fontsize=9, color=INK, va="top", linespacing=1.35)
    left.text(121, 44, "finished", fontsize=9, color=INK, ha="right")
    E = votes()
    right.bar(range(5), E, width=.56, color=[ORANGE if x > 1 else BLUE for x in E], zorder=3)
    right.axhline(0, color=INK, lw=.8, zorder=4)
    for i, x in enumerate(E):
        right.text(i, x + (1.4 if x >= -1 else -1.4), f"{x:+.0f}".replace("-", "\u2212") if abs(x) > 1 else "0", fontsize=9.5, color=INK, ha="center", va="bottom" if x >= -1 else "top")
    right.set_xticks(range(5)), right.set_xticklabels(["none", "one", "two", "three", "four"]), right.set_ylim(-27, 27), right.set_yticks([-20, -10, 0, 10, 20])
    right.set_xlabel("how many of its four neighbors are finished", fontsize=9, color=SOFT)
    fig.text(.045, .052, "Timing: each crossing of a port in a finished vacuum counts a quarter of a cycle.\nCalculated, not measured. Voxels 1e-31 m apart. The part at a corner that has to turn costs 69 kJ (one kind) to some 900 kJ (24 kinds) and isn't counted here.", fontsize=8.4, color=SOFT, va="center", linespacing=1.5)
    fig.savefig(where / "a_corner_goes_along_with_its_neighbors.png", facecolor="white")
    print("hump", round(max(b[d <= meet]) - b[0], 1), "kJ at", round(float(meet), 1), "degrees; ends", a[0].round(1), b[0].round(1), a[-1].round(1), "votes", np.round(E, 2).tolist())
