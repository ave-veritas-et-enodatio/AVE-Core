"""One picture of the result: an electron's step leaves a tied pair at the wall, and how many kinds of particle it takes to keep such pairs free.
Writes footprints.png. The foam is the flat one of row-end/re_picture.py, drawn to look at; nothing is worked out on it."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon

import fp_common  # noqa: F401  (finds the other folders)
import re_picture as old

INK, SOFT, LINE, CELL = old.INK, old.SOFT, old.LINE, old.CELL
SHARED, LEFT = old.SHARED, old.LEFT


def roomiest(cell, middle, dots, size):
    """The place in a cell that is farthest from its walls and from the dots in it."""
    tries = middle + np.random.default_rng(1).uniform(-.8, .8, (6000, 2))
    e = np.roll(cell, -1, 0) - cell
    side = np.sign(e[0, 0] * (middle - cell[0])[1] - e[0, 1] * (middle - cell[0])[0])
    room = np.min([side * (e[k, 0] * (tries - cell[k])[:, 1] - e[k, 1] * (tries - cell[k])[:, 0]) / np.linalg.norm(e[k]) for k in range(len(cell))], 0)
    if len(dots):
        room = np.minimum(room, np.linalg.norm(tries[:, None] - np.array(dots)[None], axis=2).min(1) - size)
    return tries[np.argmax(room)]


def patch(ax, p, cells, walls, way, steps, box):
    """A corner of the foam after so many steps along the way."""
    for v, c in enumerate(cells):
        ax.add_patch(Polygon(c, closed=True, facecolor="#fdeee6" if v == way[steps] else CELL, edgecolor=LINE, lw=1.6, zorder=1))
    dots = []
    for i, j in zip(way[:steps], way[1:steps + 1]):
        g = walls[tuple(sorted((i, j)))].mean(0)
        a, b = (g + .19 * (p[v] - g) / np.linalg.norm(p[v] - g) for v in (i, j))
        ax.plot(*np.array([a, b]).T, color=SHARED, lw=5, solid_capstyle="round", zorder=4)
        for q in (a, b):
            ax.add_patch(Circle(q, .095, color=SHARED, zorder=5))
            dots.append(q)
    at = roomiest(cells[way[steps]], p[way[steps]], dots, .095)
    ax.add_patch(Circle(at, .25, color=LEFT, alpha=.25, zorder=4)), ax.add_patch(Circle(at, .16, color=LEFT, zorder=6))
    ax.set_xlim(box[0], box[1]), ax.set_ylim(box[2], box[3]), ax.set_aspect("equal"), ax.axis("off")


def main():
    p, cells, walls = old.flat_foam()
    fig = plt.figure(figsize=(14, 8.6), dpi=140)
    fig.patch.set_facecolor("white")
    text = lambda x, y, s, size=13, color=INK, weight="normal", ha="left": fig.text(x, y, s, fontsize=size, color=color, weight=weight, ha=ha, va="center", linespacing=1.45)
    text(.03, .955, "When an electron steps over a wall, it leaves a footprint there: two tied halves, one on each side.", 17, weight="bold")
    # voxels in a row, away from the rim. The electron has come from outside the picture, or a voxel would hold half a unit
    way = [np.argmin(np.linalg.norm(p - [7.2, 2.6], axis=1))]
    near = lambda v: [b if a == v else a for a, b in walls if v in (a, b)]
    size = lambda a, b: np.linalg.norm(np.diff(walls[tuple(sorted((a, b)))], axis=0))
    for _ in range(4):
        way.append(max((v for v in near(way[-1]) if p[v][0] > p[way[-1]][0] + .5), key=lambda v: size(way[-1], v)))
    c = [p[way[1]][0] + 1.72, p[way[1:]].mean(0)[1]]     # its left edge cuts the wall that the electron came in by
    box = (c[0] - 2.2, c[0] + 2.2, c[1] - 1.37, c[1] + 1.37)
    says = ("An electron is one loose half. Its voxel holds\nwhole units only, so a second half sits at a wall.", "It steps over the next wall. The voxel behind\nkeeps a half, the voxel ahead adds one: a tied pair.",
            "One more step, one more pair. If pairs cost\nanything, the electron hangs on its own trail.")
    for n, s in enumerate(says):
        ax = fig.add_axes([.03 + .325 * n, .575, .29, .33])
        patch(ax, p, cells, walls, way, n + 2, box)
        text(.03 + .325 * n, .525, s, 13, SOFT)
    text(.03, .425, "The trail costs nothing if footprints form and vanish everywhere, all the time.", 17, weight="bold")
    text(.03, .378, "Particles that flicker in and out of the vacuum make them. Each kind of particle adds its share, and the electron alone is far from enough:", 13, SOFT)
    ax = fig.add_axes([.03, .1, .94, .24])
    x, names = 0., ((3, "electron, muon, tau"), (3, "3 neutrinos"), (18, "6 quarks in 3 colors"))
    spots = []
    for count, name in names:
        start = x
        for _ in range(count):
            spots.append(x)
            x += 1.
        ax.text((start + x - 1) / 2, -.95, name, fontsize=12.5, color=SOFT, ha="center", va="center")
        x += .55
    for n, s in enumerate(spots):
        ax.add_patch(Circle((s, 0), .36, color=SHARED if n < 14 else "#8dbaf0" if n < 20 else "#dbe8f8", zorder=3))
    ax.add_patch(Circle((spots[0], 0), .36, color=LEFT, zorder=4))
    for a, b, y, label, color in ((spots[0], spots[19], .85, "some 14 to 20 kinds are needed, by two ways of reckoning", INK), (spots[0], spots[23], 1.75, "24 kinds are known", INK)):
        ax.plot([a - .3, a - .3, b + .3, b + .3], [y - .22, y, y, y - .22], color=LINE, lw=1.6)
        ax.text((a + b) / 2, y + .3, label, fontsize=14, weight="bold", color=color, ha="center", va="center")
    ax.set_xlim(-.6, x), ax.set_ylim(-1.35, 2.4), ax.set_aspect("equal"), ax.set_anchor("W"), ax.axis("off")
    text(.03, .04, "Worked on paper, for steps as strong as pairs and a voxel that turns as hard as assumed before. Nobody has measured either. If steps were over some one and a half times\nas strong as pairs, 24 would not be enough. The foam is drawn to look at.", 10.5, SOFT)
    fig.savefig(fp_common.HERE / "footprints.png", facecolor="white")


if __name__ == "__main__":
    main()
