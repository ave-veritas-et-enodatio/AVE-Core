"""Draws the_click.png: how two charges that change places by way of a voxel bring its pointer back with a minus, that random ways to move the pointer all settle on exclusion, and which
states of the voxel are whole. All from the saved outputs. Usage: hu_picture.py <folder of the outputs> <picture>"""
import glob, json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1:3]
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
AT = {4: (0, 0), **{p: (math.cos(math.radians(90 - 120 * i)), math.sin(math.radians(90 - 120 * i))) for i, p in enumerate((1, 2, 3))}}     # the voxel seen along its fourth port


def swap(axes):
    """Seven moments of the swap: a voxel seen along port 4, its three neighbors, two charges and the pointer."""
    way = read("levels")["two charges change places by way of one voxel"]["way of the pointer"]
    where, words = {"A": 2, "B": 3}, ["start"]
    moments = [dict(where)]
    for step in way[1:]:
        kind, port = step["crossing"].split(" by port ")
        who = next(w for w, p in where.items() if p == (int(port) if kind == "in" else 0))
        where[who] = 0 if kind == "in" else int(port)
        moments.append(dict(where))
        words.append("%s comes in by %s" % (who, port) if kind == "in" else "%s leaves by %s" % (who, port))
    assert (way[-1]["port"], way[-1]["sign"]) == (way[0]["port"], -way[0]["sign"]) and where == {"A": 3, "B": 2}
    for i, (ax, at, step, word) in enumerate(zip(axes, moments, way, words)):
        ax.add_patch(Circle((0, 0), 1.42, fc=PALE, ec=RIM, lw=1.3, zorder=1))
        for p in (1, 2, 3):
            x, y = AT[p]
            ax.add_patch(Circle((2.08 * x, 2.08 * y), .46, fc="white", ec=RIM, lw=1.3, zorder=1))
        for p, (x, y) in AT.items():
            here = p == step["port"]
            ax.add_patch(Circle((x, y), .31, fc=INK if here else "white", ec=INK if here else RIM, lw=1.3, zorder=3))
            ax.text(x, y - .02, ("+" if step["sign"] > 0 else "−") if here else str(p), color="white" if here else SOFT, fontsize=15 if here else 9, fontweight="bold" if here else "normal", ha="center", va="center", zorder=4)
        for who, p in at.items():
            x, y = (2.08 * AT[p][0], 2.08 * AT[p][1]) if p else (.57, .33)
            ax.add_patch(Circle((x, y), .25, fc=BLUE if who == "A" else ORANGE, ec="white", lw=1.2, zorder=5))
            ax.text(x, y - .02, who, color="white", fontsize=9, fontweight="bold", ha="center", va="center", zorder=6)
        ax.text(0, -1.98, word, color=INK, fontsize=10.2, ha="center", va="center")
        if i:
            ax.text(-2.46, 0, "›", color=SOFT, fontsize=20, ha="center", va="center")
        ax.set_xlim(-2.46, 2.46)
        ax.set_ylim(-2.25, 2.6)
        ax.set_aspect("equal", anchor="N")
        ax.axis("off")


def downhill(ax):
    ends = {}
    for family, color, order in (("whole", ORANGE, 3), ("alike", BLUE, 2), ("free", BLUE, 2)):
        for f in glob.glob(os.path.join(folder, "search_%s_*.json" % family)):
            d = json.load(open(f, encoding="utf-8"))
            if d["charges"] == 10:
                floor = d["level"] - d["above charges that exclude"]
                ax.plot(range(1, len(d["way down"]) + 1), [e - floor for e in d["way down"]], color=color, lw=1.1, alpha=.75, zorder=order)
                ends.setdefault(family, []).append(d["above charges that exclude"])
    parts = read("parts")
    plain = parts["no pointer"] - parts["charges that exclude"]
    ax.axhline(plain, color=SOFT, lw=1.3, ls=(0, (4, 3)), zorder=1)
    ax.text(175, plain + .02, "no pointer, or only one of the two parts of the click", color=SOFT, fontsize=9.4, ha="right", va="bottom")
    ax.text(175, max(ends["whole"]) + .02, "%d starts without the still way" % len(ends["whole"]), color=INK, fontsize=9.8, ha="right", va="bottom")
    ax.text(175, .02, "%d starts with four ways: exclusion" % (len(ends["alike"]) + len(ends["free"])), color=INK, fontsize=9.8, ha="right", va="bottom")
    ax.set_xscale("log")
    ax.set_xlim(3, 180)
    ax.set_ylim(-.02, 1.12)
    ax.set_xticks((3, 5, 10, 20, 50, 100))
    ax.set_xticklabels(("3", "5", "10", "20", "50", "100"))
    ax.minorticks_off()
    ax.set_yticks((0, .5, 1))
    ax.set_yticklabels(("0", "0.5", "1"))
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.set_xlabel("rounds of going downhill", color=SOFT, fontsize=9)
    ax.set_ylabel("level above charges that exclude, in hops", color=SOFT, fontsize=9, labelpad=3)


def whole(ax):
    d = read("whole")["the pointer"]
    rows = [("turned once\nall the way round", max((w["whole by turns, by number of charges"] for w in d["ways"]), key=sum)),
            ("film run backwards twice,\nwith charges exchanged", [x == 1 for x in d["the film run backwards and charges exchanged twice, by number of charges"]]),
            ("film run backwards twice,\nnothing else", [x == 1 for x in d["the film run backwards twice, by number of charges"]])]
    for y, (name, states) in enumerate(rows):
        ax.text(-.7, -y, name, color=INK, fontsize=9.8, ha="right", va="center", linespacing=1.25)
        for x, good in enumerate(states):
            ax.add_patch(Circle((x, -y), .34, fc=BLUE if good else "white", ec=BLUE if good else ORANGE, lw=1.8, zorder=2))
            ax.text(x, -y - .012, "yes" if good else "no", color="white" if good else INK, fontsize=10.5, ha="center", va="center", zorder=3, fontweight="bold")
    for x in range(5):
        ax.text(x, .62, str(x), color=SOFT, fontsize=9.4, ha="center", va="center")
    ax.text(-.7, .62, "charges on the voxel", color=SOFT, fontsize=9.4, ha="right", va="center")
    ax.text(4.34, -2.72, "yes: whole units only     no: half a unit is left over", color=SOFT, fontsize=9.2, ha="right", va="center")
    ax.set_xlim(-4.15, 4.5)
    ax.set_ylim(-3.0, .95)
    ax.set_aspect("equal", anchor="NW")
    ax.axis("off")


plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(13.6, 7.0))
top = fig.add_gridspec(1, 7, left=.008, right=.998, top=.893, bottom=.60, wspace=.0)
low = fig.add_gridspec(1, 2, left=.05, right=.99, top=.425, bottom=.075, wspace=.12, width_ratios=(1, 1))


def head(x, y, title, sub):
    fig.text(x, y, title, fontsize=12.6, fontweight="bold", color=INK, ha="left", va="bottom")
    fig.text(x, y - .012, sub, fontsize=9.9, color=SOFT, ha="left", va="top")


swap([fig.add_subplot(top[0, i]) for i in range(7)])
downhill(fig.add_subplot(low[0, 0]))
whole(fig.add_subplot(low[0, 1]))
head(.015, .955, "Two charges change places by way of a voxel: its pointer comes back, with a minus", "A voxel seen along port 4, with its neighbors at ports 1, 2 and 3. The black disc is the pointer: the port it stands at, and its sign. Each crossing makes it click.")
head(.015, .50, "Left to itself, the pointer takes up the click", "One voxel with its four neighbors, ten charges, random ways to move the pointer")
head(.53, .50, "Can the electron's own half unit come from the same pointer?", "Is the voxel, with its pointer and the charges on it, back as it was?")
fig.savefig(picture, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=.18)
