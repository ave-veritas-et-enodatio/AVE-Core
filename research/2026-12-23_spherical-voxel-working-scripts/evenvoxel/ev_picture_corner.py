"""The same result for footprints along the seams: the check that a corner makes, and why the electron's trail costs nothing.
Writes a_corner_that_checks.png beside this script. Drawn to look at; nothing is worked out on it."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

INK, SOFT, RIM, BLUE = "#191919", "#666666", "#A9B3C1", "#257DE0"
FOUR = np.array([[0, 1.], [.98, -.2], [-.98, -.12], [-.2, -.66]])        # a corner's four seams, seen from a little above


def seam(ax, a, b, lit, size=1.):
    a, b = np.array(a, float), np.array(b, float)
    ax.plot(*np.array([a, b]).T, color=RIM, lw=5 * size, solid_capstyle="round", zorder=1)
    if lit:
        p, q = a + .2 * (b - a), b - .2 * (b - a)
        ax.plot(*np.array([p, q]).T, color=BLUE, lw=3.6 * size, solid_capstyle="round", zorder=3)
        ax.plot(*np.array([p, q]).T, "o", color=BLUE, ms=8.6 * size, zorder=4)


def electron(ax, at, size):
    ax.add_patch(Circle(at, 1.75 * size, color=BLUE, alpha=.22, lw=0, zorder=6)), ax.add_patch(Circle(at, size, color=BLUE, lw=0, zorder=7))
    ax.text(at[0], at[1] - .03 * size, "e", color="white", fontsize=12.5, weight="bold", ha="center", va="center", zorder=8)


def check(ax, y, lit, own, words, fits):
    at = np.array([0, y])
    for k, d in enumerate(FOUR):
        seam(ax, at, at + .8 * d, k in lit, .9)
    if own:
        electron(ax, at, .15)
    ax.text(1.3, y + .17, words, fontsize=13, color=INK, va="center")
    ax.text(1.3, y - .19, "fits" if fits else "can’t be", fontsize=13, color=SOFT, va="center")
    if not fits:
        for s in (1, -1):
            ax.plot([-.62, .62], [y - .62 * s + .08, y + .62 * s + .08], color=INK, lw=2, zorder=9)


# the net, drawn flat: corners at whole numbers, seams between neighbors, each as (corner, 0 to the right or 1 up)
ACROSS, UP = 5, 4
LOOPS = {((0, 3), 0), ((0, 2), 0), ((0, 2), 1), ((1, 2), 1),                              # a ring by itself
         ((3, 0), 0), ((4, 0), 1), ((3, 1), 0), ((3, 0), 1),                              # another one
         ((-1, 1), 0), ((0, 1), 0), ((1, 1), 1)}                                          # the electron's trail, in from the left and up
FROM, TO, STEP = (1, 2), (2, 2), ((1, 2), 0)


def net(ax, lit, at):
    for x in range(-1, ACROSS + 1):
        for y in range(-1, UP + 1):
            for way, (u, v) in enumerate(((x + 1, y), (x, y + 1))):
                inside = lambda p: 0 <= p[0] < ACROSS and 0 <= p[1] < UP
                if inside((x, y)) or inside((u, v)):
                    a, b = np.array((x, y), float), np.array((u, v), float)
                    if not inside((x, y)):
                        a = b + .5 * (a - b)
                    if not inside((u, v)):
                        b = a + .5 * (b - a)
                    ax.plot(*np.array([a, b]).T, color=RIM, lw=4.2, solid_capstyle="round", zorder=1)
                    if ((x, y), way) in lit:
                        whole = inside((x, y)) and inside((u, v))
                        p, q = a + (.2 * (b - a) if whole else 0), b - (.2 if whole else .4) * (b - a)
                        ax.plot(*np.array([p, q]).T, color=BLUE, lw=3.2, solid_capstyle="round" if whole else "butt", zorder=3)
                        for z in ((p, q) if whole else (q,)):
                            ax.plot(*z, "o", color=BLUE, ms=7.4, zorder=4)
    electron(ax, at, .16)


def passes(lit, at):
    """Every corner of the patch: its lit seams and the electron, counted together, are even in number."""
    for x in range(ACROSS):
        for y in range(UP):
            n = sum(s in lit for s in (((x, y), 0), ((x, y), 1), ((x - 1, y), 0), ((x, y - 1), 1))) + ((x, y) == at)
            assert n % 2 == 0, ("this corner does not pass", x, y, n)


def main():
    plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]
    fig = plt.figure(figsize=(14, 7.6), dpi=200)
    fig.patch.set_facecolor("white")
    text = lambda x, y, s, size=13, color=INK, weight="normal": fig.text(x, y, s, fontsize=size, color=color, weight=weight, ha="left", va="top", linespacing=1.45)
    head = text(.03, .965, "A corner of the foam doesn’t have to be a flywheel. It is enough that it checks for even.", 17, weight="bold")

    ax = fig.add_axes([.02, .285, .3, .6])
    check(ax, 4.05, (1, 2), False, "Two lit seams", True)
    check(ax, 2.2, (2,), True, "One, and the electron", True)
    check(ax, .35, (2,), False, "One by itself", False)
    ax.set_xlim(-1.05, 3.35), ax.set_ylim(-.35, 5.0), ax.set_aspect("equal"), ax.axis("off")

    after = LOOPS ^ {STEP}
    passes(LOOPS, FROM), passes(after, TO)
    for left, lit, at in ((.345, LOOPS, FROM), (.695, after, TO)):
        ax = fig.add_axes([left, .315, .285, .53])
        net(ax, lit, at)
        ax.set_xlim(-.62, ACROSS - .38), ax.set_ylim(-.62, UP - .38), ax.set_aspect("equal"), ax.axis("off")
    mid = fig.add_axes([.632, .315, .06, .53])
    mid.set_xlim(0, 1), mid.set_ylim(0, 1), mid.axis("off")
    mid.add_patch(FancyArrowPatch((.08, .5), (.92, .5), arrowstyle="-|>,head_length=9,head_width=5", color=SOFT, lw=1.8, shrinkA=0, shrinkB=0))
    mid.text(.5, .56, "one step", fontsize=12.5, color=SOFT, ha="center", va="bottom")

    text(.03, .255, "The check", 15, weight="bold")
    text(.03, .205, "Count the half units at a corner: one from\neach lit seam, one from the electron.\nThey have to be even in number, like an\nXOR gate over its four seams.", color=SOFT)
    text(.355, .255, "Why the trail costs nothing", 15, weight="bold")
    text(.355, .205, "In both patterns every corner passes. The vacuum holds all patterns that pass at once, in equal shares.\n"
                     "A step only turns one of them into another. So nothing has changed but where the electron is.", color=SOFT)
    foot = text(.355, .085, "Blue seams keep a footprint, a tied pair of half units. The net is drawn flat. On paper only, the check is put in.", 12, SOFT)
    fig.canvas.draw()
    for t in (head, foot):
        assert t.get_window_extent().x1 < .985 * fig.bbox.width, ("too wide", t.get_text())
    fig.savefig(Path(__file__).resolve().parent / "a_corner_that_checks.png", facecolor="white")


if __name__ == "__main__":
    main()
