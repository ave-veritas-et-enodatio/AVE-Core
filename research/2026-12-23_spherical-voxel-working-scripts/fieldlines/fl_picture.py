"""Draws lines_are_the_pointer.png: how two charges that change places by way of a voxel leave its field lines as they were and count minus, that just that rule lies lowest among all that read only the lines,
from random phases, and which known particles it fits. The first two from the saved outputs, the third from the list of section 9CA. Usage: fl_picture.py <folder of the outputs> <picture>"""
import glob, json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1:3]
AT = {p: (math.cos(math.radians(90 - 120 * i)), math.sin(math.radians(90 - 120 * i))) for i, p in enumerate((1, 2, 3))}                 # the voxel seen along its fourth port
STEPS = [("A", 2, "in"), ("A", 1, "out"), ("B", 3, "in"), ("B", 2, "out"), ("A", 1, "in"), ("A", 3, "out")]


def swap(axes):
    """Seven moments of the swap. The lines start out even; the rule is worked here, port by port."""
    where, odd, total = {"A": 2, "B": 3}, {1: 0, 2: 0, 3: 0, 4: 0}, 1
    moments = [(dict(where), dict(odd), total, "start", "")]
    for who, port, way in STEPS:
        before = [q for q in (1, 2, 3, 4) if q < port and odd[q]]
        sign = (-1) ** len(before)
        total *= sign
        odd[port] ^= 1
        where[who] = 0 if way == "in" else port
        says = "before %d: %s" % (port, {0: "even", 1: "odd, so minus", 2: "two odd, so even"}[len(before)]) if port > 1 else "before 1: nothing"
        moments.append((dict(where), dict(odd), total, "%s comes in by %d" % (who, port) if way == "in" else "%s leaves by %d" % (who, port), says))
    assert where == {"A": 3, "B": 2} and not any(odd.values()) and total == -1
    for i, (ax, (at, lines, sign, word, says)) in enumerate(zip(axes, moments)):
        ax.add_patch(Circle((0, 0), 1.2, fc=PALE, ec=RIM, lw=1.3, zorder=2))
        for p, (x, y) in AT.items():
            ax.plot([1.2 * x, 1.62 * x], [1.2 * y, 1.62 * y], color=INK if lines[p] else RIM, lw=5.5 if lines[p] else 1.3, solid_capstyle="butt", zorder=1)
            ax.add_patch(Circle((2.08 * x, 2.08 * y), .46, fc="white", ec=RIM, lw=1.3, zorder=2))
            ax.text(.93 * x, .93 * y - .02, str(p), color=INK if lines[p] else SOFT, fontsize=9.5, fontweight="bold" if lines[p] else "normal", ha="center", va="center", zorder=3)
        ax.text(-.02, -.05, "+" if sign > 0 else "−", color=INK if sign > 0 else ORANGE, fontsize=21, fontweight="bold", ha="center", va="center", zorder=4)
        for who, p in at.items():
            x, y = (2.08 * AT[p][0], 2.08 * AT[p][1]) if p else (.53, .30)
            ax.add_patch(Circle((x, y), .25, fc=BLUE if who == "A" else ORANGE, ec="white", lw=1.2, zorder=5))
            ax.text(x, y - .02, who, color="white", fontsize=9, fontweight="bold", ha="center", va="center", zorder=6)
        ax.text(0, -1.95, word, color=INK, fontsize=10.2, ha="center", va="center")
        ax.text(0, -2.45, says, color=INK if "minus" in says else SOFT, fontsize=9, fontweight="bold" if "minus" in says else "normal", ha="center", va="center")
        if i:
            ax.text(-2.46, 0, "›", color=SOFT, fontsize=20, ha="center", va="center")
        ax.set_xlim(-2.46, 2.46)
        ax.set_ylim(-2.7, 2.6)
        ax.set_aspect("equal", anchor="N")
        ax.axis("off")


def downhill(ax):
    ends = []
    for reads in ("full", "odd"):
        for f in glob.glob(os.path.join(folder, "search_%s_*.json" % reads)):
            if os.path.basename(f)[:-5].split("_")[2:] == [os.path.basename(f)[:-5].split("_")[2]]:
                d = json.load(open(f, encoding="utf-8"))
                floor = d["level"] - d["above charges that exclude"]
                ax.plot(range(1, len(d["way down"]) + 1), [e - floor for e in d["way down"]], color=BLUE, lw=1.1, alpha=.75, zorder=2)
                ends.append(d["above charges that exclude"])
    assert len(ends) == 24 and max(map(abs, ends)) < 1e-6
    for level, words in ((.754, "a crossing reads nothing"), (.306, "it reads its port and the number of charges")):
        ax.axhline(level, color=SOFT, lw=1.3, ls=(0, (4, 3)), zorder=1)
        ax.text(43.5, level + .02, words, color=SOFT, fontsize=9.6, ha="right", va="bottom")
    ax.text(43.5, .02, "it reads the lines: exclusion, all 24 starts", color=INK, fontsize=9.8, ha="right", va="bottom")
    ax.set_xlim(1, 44)
    ax.set_ylim(-.02, 1.12)
    ax.set_xticks((1, 10, 20, 30, 40))
    ax.set_yticks((0, .5, 1))
    ax.set_yticklabels(("0", "0.5", "1"))
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.set_xlabel("rounds of going downhill", color=SOFT, fontsize=9)
    ax.set_ylabel("level above charges that exclude, in hops", color=SOFT, fontsize=9, labelpad=3)


def known(ax):
    """Pieces of matter: electrons, neutrinos and quarks."""
    names = [("electron", 1, 1, 1), ("proton", 1, 3, 1), ("neutron", 0, 3, 1), ("neutrino", 0, 1, 1), ("W", 1, 0, 0), ("light", 0, 0, 0)]                # charge, pieces of matter, whether it excludes its like
    rows = [("excludes its like", lambda n: n[3] == 1), ("ends an odd number\nof light's lines", lambda n: n[1] % 2 == 1), ("holds an odd number\nof pieces of matter", lambda n: n[2] % 2 == 1)]
    for x, n in enumerate(names):
        ax.text(x, .66, n[0], color=INK, fontsize=9.4, ha="center", va="center")
        for y, (_, test) in enumerate(rows):
            good, fits = test(n), test(n) == (n[3] == 1)
            color = BLUE if fits else ORANGE
            ax.add_patch(Circle((x, -y), .34, fc=color if good else "white", ec=color, lw=1.8, zorder=2))
            ax.text(x, -y - .012, "yes" if good else "no", color="white" if good else INK, fontsize=10.5, ha="center", va="center", zorder=3, fontweight="bold")
    for y, (words, _) in enumerate(rows):
        ax.text(-.7, -y, words, color=INK, fontsize=9.8, ha="right", va="center", linespacing=1.25)
    ax.text(5.34, -2.72, "orange: not as in the first row.  Pieces of matter: electrons, neutrinos, quarks", color=SOFT, fontsize=9.2, ha="right", va="center")
    ax.set_xlim(-3.35, 5.5)
    ax.set_ylim(-3.0, .95)
    ax.set_aspect("equal", anchor="NW")
    ax.axis("off")


plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(13.6, 7.2))
top = fig.add_gridspec(1, 7, left=.008, right=.998, top=.893, bottom=.58, wspace=.0)
low = fig.add_gridspec(1, 2, left=.05, right=.99, top=.40, bottom=.075, wspace=.12, width_ratios=(1, 1))


def head(x, y, title, sub):
    fig.text(x, y, title, fontsize=12.6, fontweight="bold", color=INK, ha="left", va="bottom")
    fig.text(x, y - .012, sub, fontsize=9.9, color=SOFT, ha="left", va="top")


swap([fig.add_subplot(top[0, i]) for i in range(7)])
downhill(fig.add_subplot(low[0, 0]))
known(fig.add_subplot(low[0, 1]))
head(.015, .955, "Two charges change places by way of a voxel: its field lines are as they were, and it counts minus", "A voxel seen along port 4. Thick: an odd number of lines at that port. A crossing counts minus if the lines at the ports before it add up to an odd number. In the middle: the sign so far.")
head(.015, .485, "Of all rules that read only the lines, this one lies lowest", "One voxel and its four neighbors, ten charges, any phase for a crossing.\nTwo charges on one voxel count minus already. Rules that know more can lie lower.")
head(.53, .485, "But light's lines cannot be all of it", "What excludes its like, and which count goes with it")
fig.savefig(picture, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=.18)
