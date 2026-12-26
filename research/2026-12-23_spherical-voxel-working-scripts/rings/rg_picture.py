"""One picture of the result: a vacuum full of rings of rows, an electron and a positron in it, and what pays for the rows in three ways.
Writes rings_fill_the_vacuum.png. The foam is the flat one of row-end/re_picture.py, drawn to look at; nothing is worked out on it. In a flat
foam three voxels meet at a point, in a real one along a seam. The rings are one throw of the dice: every ring move done or not, evenly."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon

import rg_common  # noqa: F401  (finds the other folders)
import re_picture as old

INK, SOFT, LINE, CELL = old.INK, old.SOFT, old.LINE, old.CELL
SHARED, LEFT, GOOD, BAD = old.SHARED, old.LEFT, old.GOOD, "#c0392b"
WIDE, HIGH = old.WIDE, old.HIGH


def lit_walls(p, walls, row, seed):
    """Start with the row from one end to the other, then change the three walls of every seam over with a chance of one half."""
    lit = {tuple(sorted(q)) for q in zip(row, row[1:])}
    touch = {}
    for i, j in walls:
        touch.setdefault(i, set()).add(j), touch.setdefault(j, set()).add(i)
    rng = np.random.default_rng(seed)
    for i, j in sorted(walls):
        for k in sorted(touch[i] & touch[j]):
            if k > j and rng.random() < .5:
                lit ^= {(i, j), (i, k), (j, k)}
    odd = [v for v in range(len(p)) if sum(v in q for q in lit) % 2]
    assert sorted(odd) == sorted((row[0], row[-1]))
    return lit


def vacuum(ax):
    p, cells, walls = old.flat_foam()
    row = old.way_through(p, walls, [3.0, 2.2], [12.2, 3.0], lambda x: 2.7)
    lit = lit_walls(p, walls, row, 11)
    for c in cells:
        ax.add_patch(Polygon(c, closed=True, facecolor=CELL, edgecolor=LINE, lw=1.3, zorder=1))
    dots = []
    for i, j in lit:
        g = walls[i, j].mean(0)
        a, b = (g + .165 * (p[v] - g) / np.linalg.norm(p[v] - g) for v in (i, j))
        ax.plot(*np.array([a, b]).T, color=SHARED, lw=2.9, solid_capstyle="round", zorder=4)
        for q in (a, b):
            ax.add_patch(Circle(q, .072, color=SHARED, zorder=5))
            dots.append(q)
    for v in (row[0], row[-1]):
        ax.add_patch(Polygon(cells[v], closed=True, facecolor="#fdeee6", edgecolor=LINE, lw=1.3, zorder=2))
        tries = p[v] + np.random.default_rng(1).uniform(-.45, .45, (4000, 2))      # the loose half where there is most room
        c = cells[v]
        e = np.roll(c, -1, 0) - c
        side = np.sign((e[0, 0] * (p[v] - c[0])[1] - e[0, 1] * (p[v] - c[0])[0]))
        room = np.min([side * (e[k, 0] * (tries - c[k])[:, 1] - e[k, 1] * (tries - c[k])[:, 0]) / np.linalg.norm(e[k]) for k in range(len(c))], 0)
        free = np.linalg.norm(tries[:, None] - np.array(dots)[None], axis=2).min(1) - .072
        at = tries[np.argmax(np.minimum(room, free))]
        ax.add_patch(Circle(at, .23, color=LEFT, alpha=.25, zorder=4))
        ax.add_patch(Circle(at, .14, color=LEFT, zorder=6))
    ax.set_xlim(.45, WIDE - .45), ax.set_ylim(.3, HIGH - .3), ax.set_aspect("equal"), ax.axis("off")
    print("%d of %d walls are lit" % (len(lit), len(walls)))
    return p[row[0]], p[row[-1]]


def main():
    fig = plt.figure(figsize=(14, 8.1), dpi=140)
    fig.patch.set_facecolor("white")
    fig.text(.03, .955, "The whole vacuum is full of rings that keep forming and parting. In each voxel the halves come in even numbers.", fontsize=15.5, weight="bold", color=INK, va="center")
    fig.text(.03, .915, "Only at an electron, or at a positron, is one half left over.", fontsize=15.5, weight="bold", color=INK, va="center")
    ax = fig.add_axes([.03, .35, .94, .535], anchor="W")
    a, b = vacuum(ax)
    for at, name in ((a, "positron"), (b, "electron")):
        x = .03 + .94 * (at[0] - .45) / (WIDE - .9)
        fig.text(x, .318, name + ", with half a unit", fontsize=13, weight="bold", color=LEFT, ha="center", va="center")
    cards = (("x", BAD, "Plain contacts pay for\na row that lies still", "The electron hangs on a string:\nat least 31 J for every voxel"),
             ("x", BAD, "Rings change, their\nhalves stay behind", "The electron runs free,\nbut its half unit is gone"),
             ("v", GOOD, "Rings change and take\ntheir halves along", "The electron runs free and keeps\nits half unit. The rings pay"))
    for n, (mark, color, head, text) in enumerate(cards):
        x = .03 + n * .325
        badge = fig.add_axes([x, .185, .03, .052])
        badge.add_patch(Circle((.5, .5), .48, color=color))
        if mark == "v":
            badge.plot([.27, .44, .74], [.5, .32, .7], color="white", lw=3.4, solid_capstyle="round", solid_joinstyle="round")
        else:
            badge.plot([.32, .68], [.32, .68], color="white", lw=3.4, solid_capstyle="round"), badge.plot([.32, .68], [.68, .32], color="white", lw=3.4, solid_capstyle="round")
        badge.set_xlim(0, 1), badge.set_ylim(0, 1), badge.set_aspect("equal"), badge.axis("off")
        fig.text(x + .042, .212, head, fontsize=14, weight="bold", color=INK, va="center", linespacing=1.35)
        fig.text(x + .042, .115, text, fontsize=12.5, color=SOFT, va="center", linespacing=1.45)
    fig.text(.03, .03, "One throw of the dice on a flat foam, drawn to look at. The joules are for voxels 3.5e-29 m apart.", fontsize=10.5, color=SOFT, va="center")
    fig.savefig(rg_common.HERE / "rings_fill_the_vacuum.png", facecolor="white")


if __name__ == "__main__":
    main()
