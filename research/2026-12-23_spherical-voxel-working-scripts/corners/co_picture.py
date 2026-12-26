"""One picture of the idea: where the electron sits, how it goes, and why two of them keep apart. Writes electrons_on_the_corners_of_a_foam.png.
Drawn to look at; nothing is worked out on it."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

from co_common import HERE

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
FOUR = np.array([[0, 0, 1.], [np.sqrt(8) / 3, 0, -1 / 3], [-np.sqrt(2) / 3, np.sqrt(2 / 3), -1 / 3], [-np.sqrt(2) / 3, -np.sqrt(2 / 3), -1 / 3]])


def look(points, turn=20, tilt=17):
    """The three-way world on the sheet, from a little above."""
    a, b = np.radians((turn, tilt))
    x, y, z = np.atleast_2d(points).T
    side, deep = np.cos(a) * x - np.sin(a) * y, np.sin(a) * x + np.cos(a) * y
    return np.c_[side, np.cos(b) * z + np.sin(b) * deep]


def corner(ax, at=(0, 0), size=1., walls=True, turn=20):
    at = np.array(at, float)
    ends = look(FOUR, turn) * size + at
    if walls:
        for i in range(4):
            for j in range(i):
                ax.add_patch(Polygon(np.array([at, *(look([FOUR[i], .62 * (FOUR[i] + FOUR[j]), FOUR[j]], turn) * size + at)]), closed=True, facecolor=PALE, alpha=.55, edgecolor="none", zorder=1))
    for e in ends:
        ax.plot(*np.array([at, e]).T, color=RIM, lw=5 * size ** .5, solid_capstyle="round", zorder=2)
    return ends


def half(ax, at, size=.1):
    ax.add_patch(Circle(at, 1.7 * size, color=BLUE, alpha=.22, zorder=6)), ax.add_patch(Circle(at, size, color=BLUE, zorder=7))


def main():
    fig = plt.figure(figsize=(14, 7.6), dpi=200)
    fig.patch.set_facecolor("white")
    text = lambda x, y, s, size=13, color=INK, weight="normal": fig.text(x, y, s, fontsize=size, color=color, weight=weight, ha="left", va="top", linespacing=1.45)
    text(.03, .965, "At every corner of a foam four seams meet, always at the same angle. That could be what keeps two electrons apart.", 17, weight="bold")

    ax = fig.add_axes([.03, .3, .29, .56])              # where it sits
    corner(ax)
    for v in look(-.62 * FOUR):
        for r, a in ((.27, .10), (.19, .14), (.11, .2)):
            ax.add_patch(Circle(v, r, color=ORANGE, alpha=a, lw=0, zorder=3))
    half(ax, (0, 0))
    ax.set_xlim(-1.12, 1.12), ax.set_ylim(-1.0, 1.12)

    ax = fig.add_axes([.355, .3, .29, .56])             # how it goes
    way = np.array([[-1.75, -.35], [-.95, .2], [-.05, -.2], [.8, .32], [1.65, -.1]])
    out = {0: [(-.35, .75), (-.55, -.6)], 1: [(-.25, .8), (.3, -.75)], 2: [(-.4, -.75), (.35, .75)], 3: [(-.2, .8), (.35, -.8)], 4: [(.3, .75), (.45, -.55)]}
    for k, p in enumerate(way):
        for d in out[k]:
            ax.plot(*np.array([p, p + .62 * np.array(d)]).T, color=PALE, lw=5, solid_capstyle="round", zorder=1)
    ax.plot(*way.T, color=RIM, lw=5, solid_capstyle="round", solid_joinstyle="round", zorder=2)
    for a, b in zip(way[:3], way[1:4]):
        p, q = a + .17 * (b - a), b - .17 * (b - a)
        ax.plot(*np.array([p, q]).T, color=BLUE, lw=2.2, zorder=4)
        for s in (p, q):
            ax.add_patch(Circle(s, .07, color=BLUE, zorder=5))
    half(ax, way[3], .115)
    ax.add_patch(FancyArrowPatch(way[3] + (.22, .2), way[4] + (.02, .36), connectionstyle="arc3,rad=-.3", arrowstyle="-|>", mutation_scale=16, color=SOFT, lw=1.6, zorder=6))
    ax.set_xlim(-2.05, 2.05), ax.set_ylim(-1.94, 1.94)

    ax = fig.add_axes([.68, .3, .29, .56])              # why two keep apart
    for row, (first, sign) in enumerate(((0, "+"), (1, "\u2212"))):
        y = .98 - 1.95 * row
        e = corner(ax, (-1.0, y), .82, walls=False)
        ways = ((e[1], e[0]), (e[2], e[0]))
        for n in range(2):
            k = n if first == 0 else 1 - n
            a, b = ways[k]
            c = np.array([-1.0, y])
            off = np.array([.12, .05]) if k == 0 else np.array([-.12, .05])
            t = np.linspace(0, 1, 30)[:, None]
            path = (1 - t) ** 2 * (a * .93 + c * .07 + off * .6) + 2 * t * (1 - t) * (c + off) + t ** 2 * (b * .93 + c * .07 + off * .6)
            color = BLUE if k == 0 else ORANGE
            ax.plot(*path[:-3].T, color=color, lw=2.4, zorder=5)
            ax.add_patch(FancyArrowPatch(path[-6], path[-1], arrowstyle="-|>", mutation_scale=16, color=color, lw=0, zorder=6))
            ax.text(*(path[0] + (.2 if k == 0 else -.2, -.06)), "1st" if n == 0 else "2nd", fontsize=12.5, color=SOFT, ha="center", va="center")
        ax.text(.45, y + .02, "ends as", fontsize=13, color=SOFT, ha="center", va="center")
        ax.add_patch(Circle((1.35, y), .42, facecolor="white", edgecolor=RIM, lw=2, zorder=3))
        ax.text(1.35, y - .01, sign, fontsize=30, color=INK, ha="center", va="center", zorder=4)
    ax.set_xlim(-2.05, 2.05), ax.set_ylim(-1.94, 1.94)

    for ax in fig.axes:
        ax.set_aspect("equal"), ax.axis("off")
    says = (("Where it sits", "Its half unit of turning (blue) sits at a corner.\nIts charge (orange) is shared by the four voxels\nthat meet there."),
            ("How it goes", "From corner to corner along the seams.\nEvery seam it has passed keeps a tied pair\nof half units: its footprint."),
            ("Why two keep apart", "Every way through a corner turns the bond\nthere by exactly half a turn. Two electrons that\npass in the other order leave it a full turn apart.\nFor half a unit of turning that is a minus."))
    for n, (head, s) in enumerate(says):
        text(.03 + .325 * n, .285, head, 15, weight="bold")
        text(.03 + .325 * n, .238, s, 13, SOFT)
    text(.03, .05, "On paper only. The bond at the corner is put in, not found.", 13, SOFT)
    fig.savefig(HERE / "electrons_on_the_corners_of_a_foam.png", facecolor="white")


if __name__ == "__main__":
    main()
