"""Draws one_swap_one_turn.png: how the voxel sits while two charges trade places by way of it, the lowest levels of a closed block of eight voxels with and
without the notch, and how exact the notch has to be. All numbers from the saved outputs. Usage: nt_picture.py <folder of the outputs> <picture>"""
import glob, json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
from matplotlib.path import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt_voxel import NOTCH, PORTS, solid, turned

INK, SOFT, FACE, BACK, RIM, BLUE, ORANGE = "#191919", "#666666", "#EEF1F6", "#D5DBE4", "#A9B3C1", "#257DE0", "#F47230"
folder, picture = sys.argv[1:3]
CHECKED = os.path.join(folder, "..", "checked", "out", "exclusion")
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))


def axes(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    ax.minorticks_off()
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)


def swap(ax):
    """Four moments, seen along an axis on which the four ports stand in a square. One arm of the voxel is marked, so that its turns can be followed."""
    where = [np.array(p[:2]) * math.sqrt(3) for p in PORTS]                                        # the ports' places in the drawing
    a, b, c = 0, 1, 2
    sit, both, places = np.eye(3), np.eye(2, dtype=complex), {"1": a, "2": b}
    moments = [(sit, dict(places), None, "start")]
    for charge, start, end in (("1", a, c), ("2", b, a), ("1", c, b)):
        sit = solid(PORTS[end], -NOTCH) @ solid(PORTS[start], NOTCH) @ sit
        both = turned(.5, PORTS[end], -NOTCH) @ turned(.5, PORTS[start], NOTCH) @ both
        places[charge] = end
        moments.append((sit, dict(places), (charge, start, end), ""))
    assert abs(sit - np.eye(3)).max() < 1e-9 and abs(both + np.eye(2)).max() < 1e-9                # it sits as before, and has gone once all the way round
    for n, (sit, places, hop, _) in enumerate(moments):
        x0, y0 = 4.6 * (n % 2), -4.55 * (n // 2)
        arms = [int(np.argmin([np.linalg.norm(sit @ p - q) for q in PORTS])) for p in PORTS]        # where each arm of the voxel points now
        for i, q in enumerate(where):
            ax.add_patch(Circle((x0 + 1.42 * q[0], y0 + 1.42 * q[1]), .40, facecolor="white", edgecolor=RIM, lw=1.2, zorder=2))
        for i, port in enumerate(arms):
            q = where[port]
            ax.plot((x0, x0 + .72 * q[0]), (y0, y0 + .72 * q[1]), color=INK if i == 3 else BACK, lw=6.5 if i == 3 else 5, solid_capstyle="round", zorder=3 if i != 3 else 4)
        ax.add_patch(Circle((x0, y0), .52, facecolor=FACE, edgecolor=RIM, lw=1.2, zorder=5))
        for charge, port in places.items():
            q = where[port]
            ax.add_patch(Circle((x0 + 1.42 * q[0], y0 + 1.42 * q[1]), .30, facecolor=BLUE if charge == "1" else ORANGE, edgecolor="white", lw=1, zorder=6))
            ax.text(x0 + 1.42 * q[0], y0 + 1.42 * q[1] - .02, charge, color="white" if charge == "1" else INK, fontsize=9, ha="center", va="center", zorder=7, fontweight="bold")
        if hop:
            s, e = 1.08 * where[hop[1]], 1.08 * where[hop[2]]
            bend = -.75 * (s + e) / 2                                                               # so that the way leads through the voxel
            path = Path([(x0 + s[0], y0 + s[1]), (x0 + bend[0], y0 + bend[1]), (x0 + e[0], y0 + e[1])], [Path.MOVETO, Path.CURVE3, Path.CURVE3])
            ax.add_patch(FancyArrowPatch(path=path, arrowstyle="-|>", mutation_scale=11, color=BLUE if hop[0] == "1" else ORANGE, lw=2, zorder=8))
        ax.text(x0, y0 - 2.18, ("start", "half a turn", "half a turn, second axis", "half a turn, third axis")[n], color=SOFT if n == 0 else INK, fontsize=9.5, ha="center", va="center")
    ax.set_xlim(-2.1, 6.7)
    ax.set_ylim(-7.0, 2.0)
    ax.set_aspect("equal")
    ax.axis("off")


def levels(ax):
    """The lowest level of 1 to 4 charges on the closed block of eight, any number to a voxel."""
    many, fill = read("many_8"), read("fill")
    plain = [fill["1"]["plain"]] + [many[n]["plain"] for n in "234"]
    notch = [fill["1"]["notch, half a unit"]] + [many[n]["notch"] for n in "234"]
    side = [min(("excluding, signs that multiply to plus", "to minus"), key=lambda s: abs(fill[n][s] - fill[n]["notch, half a unit"])) for n in "1234"]
    other = [fill[n][s] for n, s in zip("1234", side)]
    x = range(1, 5)
    ax.plot(x, plain, "-o", color=ORANGE, lw=2, ms=8, mec="white", mew=1, zorder=3)
    ax.plot(x, notch, "-o", color=BLUE, lw=2, ms=8, mec="white", mew=1, zorder=4)
    ax.plot(x, other, "o", ms=14, mfc="none", mec=INK, mew=1.3, zorder=5)
    ax.text(3.08, -12.9, "plain: all share one wave", color=INK, fontsize=9.8, ha="right", va="center")
    ax.text(4.18, -5.55, "with the notch", color=INK, fontsize=9.8, ha="right", va="center", fontweight="bold")
    ax.annotate("rings: charges\nthat exclude", (2, other[1] - .45), (1.05, -9.2), color=INK, fontsize=9.8, ha="left", va="top", linespacing=1.25, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9, shrinkB=2))
    axes(ax, (.7, 4.3), (-17, -2.4))
    ax.set_xticks(x)
    ax.set_yticks((-16, -12, -8, -4))
    ax.set_yticklabels(("−16", "−12", "−8", "−4"))
    ax.set_xlabel("charges on eight voxels", color=SOFT, fontsize=9)
    ax.set_ylabel("lowest level, in strengths of a hop", color=SOFT, fontsize=9, labelpad=2)


def exact(ax):
    rows = sorted((d["degrees"], d.get("share", d.get("share, with the seats anyhow"))) for d in (json.load(open(f)) for f in glob.glob(os.path.join(folder, "angle_*.json"))))
    x, y = zip(*rows[1:])
    others = [json.load(open(os.path.join(CHECKED, "angle_%s.json" % n)))["share of these states by angle"] for n in ("8b", "8c", "8d")]        # three more closed blocks of eight, added after an independent check
    safe = (90, 150)
    assert min(share for block in [{str(d): v for d, v in rows}] + others for d, share in block.items() if safe[0] <= float(d) <= safe[1]) > .5
    ax.add_patch(Rectangle((safe[0], 0), safe[1] - safe[0], 1.08, facecolor=FACE, edgecolor="none", zorder=0))
    for block in others:
        ax.plot([float(d) for d in block], list(block.values()), color=RIM, lw=1.2, zorder=2)
    ax.plot(x, y, "-o", color=BLUE, lw=2, ms=5.5, mec="white", mew=.8, zorder=3)
    ax.plot((0, 180), (.5, .5), color=RIM, lw=1, ls=(0, (4, 3)), zorder=1)
    ax.text(120, .26, "%d to %d\ndegrees, on all\nfour blocks" % safe, color=INK, fontsize=9.8, ha="center", va="center", linespacing=1.3)
    ax.text(120, 1.045, "a third of a turn", color=INK, fontsize=9.8, ha="center", va="bottom", fontweight="bold")
    axes(ax, (0, 184), (0, 1.14))
    ax.set_xticks((0, 60, 120, 180))
    ax.set_yticks((0, .5, 1))
    ax.set_yticklabels(("0", "half", "all"))
    ax.set_xlabel("turn at each crossing, in degrees", color=SOFT, fontsize=9)
    ax.set_ylabel("share of the excluding state", color=SOFT, fontsize=9, labelpad=2)


shows = [(swap, "Two charges trade places through a\nvoxel, and it turns once all the way round", "The dark arm shows how the voxel sits. If it has half a unit\nof spin, one full turn counts minus, and so does the swap."),
         (levels, "Such voxels keep a few charges\nfrom sharing one wave", "Any number may stand on a voxel, at no cost. Packed closer\nthey do share one. With at most one on a voxel every level\nis exactly that of the rings."),
         (exact, "The notch need not be exact", "Share of the lowest state of four charges on eight voxels\nthat is the one of the exact notch. Gray: three other\nblocks of eight.")]
fig = plt.figure(figsize=(12.9, 5.0), dpi=170, facecolor="white")
for n, (draw, head, foot) in enumerate(shows):
    left = .012 + .338 * n
    ax = fig.add_axes((left + (0 if n == 0 else .035), .235 if n else .125, .297 if n == 0 else .262, .565 if n else .715))
    draw(ax)
    fig.text(left, .975, head, color=INK, fontsize=11.5, fontweight="bold", va="top", linespacing=1.3)
    fig.text(left, .095, foot, color=SOFT, fontsize=9.8, va="top", linespacing=1.4)
fig.savefig(picture, facecolor="white", bbox_inches="tight", pad_inches=.12)
