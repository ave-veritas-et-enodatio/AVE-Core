"""Draws exclusion_by_itself.png: how far a vacuum of plain charges lies above one whose charges exclude each other, that the two rules pay only together, and the way from the one
to the other. All numbers from the saved outputs. Usage: bi_picture.py <folder of the outputs> <picture>"""
import json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#C9D3E0"
folder, picture = sys.argv[1:3]
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
AXES = ("cube axis", "port")
SUM = "sum after groups of 0, 1, 2 ... contacts"


def axes(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)


def groups(s):
    """Plain above both rules by the sum over open groups with up to four contacts, the lower of the two directions."""
    plain, both = (read("sum_%s_4_%g_%d" % (vacuum, s, 5 if s == 1.5 else 4)) for vacuum in ("plain", "both"))
    return min(plain[a][SUM][4] for a in AXES) - both["any direction"][SUM][4]


def nets(vacuum, s, cells=2, points=4):
    return min(x["above both rules by"] for x in read("closed_%d_%s_4_%g_%d" % (cells, vacuum, s, points)).values() if isinstance(x, dict))


def by_strength(ax):
    swaps = (.5, 1, 1.5, 2)
    ax.axhline(0, color=BLUE, lw=2.2, zorder=2)
    for weigh, line, mark, color, width, size in ((nets, "-", "o", ORANGE, 2.2, 8), (groups, "--", "s", SOFT, 1.6, 6.5)):
        level = [weigh("plain", s) if weigh is nets else weigh(s) for s in swaps]
        ax.plot(swaps, level, line, color=color, lw=width, zorder=3)
        ax.plot(swaps[:3], level[:3], mark, color=color, ms=size, mec="white", mew=1.2, zorder=4)
        ax.plot(swaps[3:], level[3:], mark, color="white", ms=size, mec=color, mew=1.8, zorder=4)
    ax.text(2.1, .118, "open at 2:\nplain charges\nmay run in step", color=SOFT, fontsize=9, ha="right", va="top", linespacing=1.3)
    ax.text(.42, .004, "charges exclude each other", color=INK, fontsize=9.8, ha="left", va="bottom")
    axes(ax, (.4, 2.12), (-.02, .26))
    ax.set_xticks(swaps)
    ax.set_xticklabels(("0.5", "1", "1.5", "2"))
    ax.set_yticks((0, .1, .2))
    ax.set_xlabel("strength of the swap, in hops", color=SOFT, fontsize=9)
    ax.set_ylabel("above the lowest vacuum, in hops a voxel", color=SOFT, fontsize=9, labelpad=3)
    lines = [plt.Line2D([], [], color=ORANGE, lw=2.2, marker="o", ms=7, mec="white"), plt.Line2D([], [], color=SOFT, lw=1.6, ls="--", marker="s", ms=6, mec="white")]
    ax.legend(lines, ("small closed nets", "all small groups, added up"), title="charges count plain, weighed by", loc="upper left", frameon=False, fontsize=9, title_fontsize=9, labelcolor=SOFT, alignment="left")


def together(ax):
    level = [("both", "both\nrules"), ("plain", "neither"), ("turning", "turning\nalone"), ("own", "own rule\nalone")]
    for i, (vacuum, _) in enumerate(level):
        e = 0 if vacuum == "both" else nets(vacuum, 1.5, 3, 2)
        ax.bar(i, e, width=.55, color=ORANGE if vacuum == "plain" else PALE, zorder=2)
        if vacuum == "both":
            ax.plot([i - .275, i + .275], [0, 0], color=BLUE, lw=4, zorder=4, solid_capstyle="butt", clip_on=False)
        ax.text(i, e + .012, "%.2f" % e if e else "0", color=INK, fontsize=10, ha="center", va="bottom")
    axes(ax, (-.55, 3.55), (0, .58))
    ax.set_xticks(range(4))
    ax.set_xticklabels([w for _, w in level], fontsize=9.3, color=INK)
    ax.set_yticks((0, .2, .4))
    ax.set_ylabel("above the lowest vacuum, in hops a voxel", color=SOFT, fontsize=9, labelpad=3)


def the_way(ax):
    """The block of four starts from its best signs round its short closed ways (corrected after an independent check: from signs that are all alike it seemed to have no hill)."""
    first = read("first_star")
    star = [(0, min(first[a]["level by voxels with both rules"]["none"] for a in AXES))] + [(d, min(read("open_star_%d" % d)[a]["level"] for a in AXES)) for d in (20, 40, 60, 80, 100)] + [(120, first["both rules"])]
    block = sorted((int(d), e) for d, e in read(os.path.join("..", "checked", "out", "exclusion", "way"))["level by degrees"].items())
    for way, color, words, at in ((star, ORANGE, "one voxel with\nits four neighbors", (39, .68)), (block, BLUE, "a closed block of four,\nsigns at their best", (71, 1.5))):
        ax.plot([d for d, _ in way], [e - way[0][1] for _, e in way], "-o", color=color, lw=2.2, ms=7, mec="white", mew=1.2, zorder=3, clip_on=False)
        ax.text(*at, words, color=INK, fontsize=9.6, ha="left", va="center", linespacing=1.25)
    ax.axhline(0, color=RIM, lw=1, zorder=1)
    axes(ax, (0, 123), (-.2, 1.9))
    ax.set_xticks((0, 60, 120))
    ax.set_xticklabels(("0\nplain", "60", "120\nexcluding"))
    ax.set_yticks((0, .5, 1, 1.5))
    ax.set_yticklabels(("0", "0.5", "1", "1.5"))
    ax.set_xlabel("turn at each crossing, in degrees", color=SOFT, fontsize=9)
    ax.set_ylabel("level against plain charges, in hops", color=SOFT, fontsize=9, labelpad=3)


plt.rcParams["font.family"] = "DejaVu Sans"
fig, ax = plt.subplots(1, 3, figsize=(13.2, 4.9), gridspec_kw={"wspace": .27, "left": .05, "right": .985, "top": .80, "bottom": .17, "width_ratios": (1.05, .9, 1.0)})
for a, f, head, sub in zip(ax, (by_strength, together, the_way), ("The vacuum lies lowest if charges exclude", "The two rules pay only together", "There is a hill on the way"),
                           ("The endless vacuum at the balance, two ways of weighing", "The endless vacuum, swap 1.5, by closed nets", "Both turns of every voxel opened together, swap 1.5")):
    f(a)
    a.set_title(head + "\n", loc="left", fontsize=12.2, fontweight="bold", color=INK, pad=10)
    a.text(0, 1.035, sub, transform=a.transAxes, fontsize=9.8, color=SOFT, ha="left", va="bottom")
fig.savefig(picture, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=.18)
