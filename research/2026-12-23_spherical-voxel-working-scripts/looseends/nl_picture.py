"""Draws loose_ends.png: which particles have an odd number of loose ends, by what numbers the vacuum may let go of lines, and what single ends in step do to a lone end that reads the lines. The counts and the two charts are from
the saved outputs. Usage: nl_picture.py <folder of the outputs> <picture>"""
import json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1:3]
load = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
plt.rcParams["font.family"] = "DejaVu Sans"

count = load("count")
ends = {**{k: v["line ends"] for k, v in count["fourteen"].items()}, **{k: v["line ends"] for k, v in count["atoms"].items()}}
ROW = [("neutrino", "neutrinos", (0, 0, 0, 1)), ("electron", "electron", (0, 0, 0, 1)), ("neutron", "neutron", (1, 1, 1, 0)), ("proton", "proton", (1, 1, 1, 0)), ("hydrogen atom", "hydrogen", (1, 1, 1, 1)), ("W", "W", (0, 0, 0, 0)), ("light", "photon", (0, 0, 0, 0))]


def particle(ax, name, key, loose):
    """Four strands come in from the left. A strand that ends on the particle is thick and has a dot at its end; the others are left out of the count and drawn thin, running past."""
    assert ends[key] == sum(loose), (name, ends[key])
    odd = sum(loose) % 2
    ax.add_patch(Circle((.62, 0), .98, fc=PALE, ec=RIM, lw=1.2, zorder=1))
    for i, has in enumerate(loose):
        y = .54 - .36 * i
        if has:
            ax.plot([-1.75, .62], [y, y], color=INK, lw=3, solid_capstyle="butt", zorder=2)
            ax.add_patch(Circle((.62, y), .15, fc=BLUE if odd else "white", ec=BLUE, lw=1.6, zorder=3))
        else:
            ax.plot([-1.75, 1.95], [y, y], color=RIM, lw=1.0, zorder=2)
    n = sum(loose)
    ax.text(.1, -1.42, name, color=INK, fontsize=11, ha="center", va="center")
    ax.text(.1, -1.86, {0: "no loose end", 1: "1 loose end"}.get(n, "%d loose ends" % n), color=SOFT, fontsize=9.2, ha="center", va="center")
    ax.text(.1, -2.27, "keeps apart" if odd else "can share", color=BLUE if odd else SOFT, fontsize=9.6, fontweight="bold" if odd else "normal", ha="center", va="center")
    ax.set_xlim(-1.85, 2.05)
    ax.set_ylim(-2.5, 1.15)
    ax.set_aspect("equal", anchor="N")
    ax.axis("off")


def grid(ax, N, x0, title, cells):
    side = .78
    for i in range(N):
        for j in range(N):
            minus = cells(i, j)
            ax.add_patch(Rectangle((x0 + i * side, j * side), side * .94, side * .94, fc=PALE if minus else ORANGE, ec="none", zorder=1))
            ax.text(x0 + (i + .47) * side, (j + .45) * side, "−" if minus else "+", color=INK if minus else "white", fontsize=17, fontweight="bold", ha="center", va="center", zorder=2)
        ax.text(x0 + (i + .47) * side, -.17, str(i), color=SOFT, fontsize=9, ha="center", va="center")
        ax.text(x0 - .16, (i + .47) * side, str(i), color=SOFT, fontsize=9, ha="center", va="center")
    ax.text(x0 + N * side / 2 - .02, -.48, "lines at one port", color=SOFT, fontsize=9.2, ha="center", va="center")
    ax.text(x0 - .42, N * side / 2 - .02, "at another", color=SOFT, fontsize=9.2, ha="center", va="center", rotation=90)
    ax.text(x0 - .02, N * side + .2, title, color=INK, fontsize=10.4, ha="left", va="center")


fig = plt.figure(figsize=(13.8, 6.9), facecolor="white")
fig.text(.02, .958, "What keeps apart is one loose end, not electric charge", fontsize=14.5, fontweight="bold", color=INK, va="center")
fig.text(.02, .915, "Four strands run on every contact. Thick: a line that ends on the particle. Whatever has an odd number of loose ends keeps out of its like's way.", fontsize=10.2, color=SOFT, va="center")
for i, (name, key, loose) in enumerate(ROW):
    particle(fig.add_axes([.02 + i * .138, .53, .132, .36]), name, key, loose)

fig.text(.02, .52, "The vacuum may take lines in by twos, not by threes", fontsize=14.5, fontweight="bold", color=INK, va="center")
fig.text(.02, .477, "Minus: two crossings count opposite in the two orders. By threes one way in nine never does.", fontsize=10.2, color=SOFT, va="center")
ax = fig.add_axes([.02, .015, .46, .43])
three = load("upto_3_0")["how two crossings count, by the lines at their two ports: mean over the rest"]
assert all(load("upto_3_%d" % s)["how two crossings count, by the lines at their two ports: mean over the rest"][k][0] * three[k][0] > .9 for s in range(8) for k in three)
assert sum(v[0] > .9 for v in three.values()) == 1 and sum(v[0] < -.9 for v in three.values()) == 8
grid(ax, 2, .62, "known only as odd or even", lambda i, j: True)
grid(ax, 3, 3.35, "known only up to three", lambda i, j: three["%d,%d" % (i, j)][0] < 0)
ax.set_xlim(0, 6.15)
ax.set_ylim(-.7, 2.75)
ax.set_aspect("equal", anchor="NW")
ax.axis("off")

fig.text(.56, .52, "Single ends in step would tie the electron down", fontsize=14.5, fontweight="bold", color=INK, va="center")
fig.text(.56, .477, "A cage of ten voxels. A wrong ring costs %.0f hops, a single end nothing." % (2 * load("coat_8.5")["K2"]), fontsize=10.2, color=SOFT, va="center")
ax = fig.add_axes([.605, .115, .37, .325])
scan = load("coat_8.5")["scan"]
x = [p["S over K2"] * 8.5 for p in scan if p["S over K2"] <= 1]
for key, color, words, at in (("an end that reads the lines gains", BLUE, "an electron: it reads the lines", (4.6, 1.27)), ("an end that reads nothing gains", ORANGE, "an end that reads nothing", (1.45, 2.1))):
    ax.plot(x, [p[key] for p in scan if p["S over K2"] <= 1], color=color, lw=2.2, marker="o", ms=4, mec="white", mew=.6, zorder=3)
    ax.text(*at, words, color=INK, fontsize=10, ha="left", va="center")
ax.set_xlim(0, 8.7)
ax.set_ylim(.9, 2.6)
ax.set_yticks([1, 1.5, 2, 2.449], ["1", "1.5", "2", "free"])
ax.set_xticks([0, 2, 4, 6, 8])
ax.tick_params(colors=SOFT, length=0, labelsize=9.5)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for side in ("left", "bottom"):
    ax.spines[side].set_color(RIM)
ax.axhline(2.449, color=RIM, lw=1, ls=(0, (4, 3)), zorder=1)
ax.set_xlabel("how easily single ends slip across a contact, in hops", color=SOFT, fontsize=10)
ax.set_ylabel("gained by running, in hops", color=SOFT, fontsize=10)
fig.savefig(picture, dpi=200)
