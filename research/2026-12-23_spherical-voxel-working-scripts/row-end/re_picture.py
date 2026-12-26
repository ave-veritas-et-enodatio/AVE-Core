"""One picture of the result: a row of voxels through a foam with half a unit left over at both ends, a row closed round three voxels, and
how the row does in the three tests. Writes half_left_over_in_foam.png. The foam is a flat one, drawn to look at; nothing is worked out on
it. In a flat foam three voxels meet at a point, in a real one along a seam."""
import heapq

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon
from scipy.spatial import Voronoi

import re_common as re

INK, SOFT, LINE, CELL, ROW = "#191919", "#666666", "#b9c2cc", "#f7f8fa", "#dfe9f6"
SHARED, LEFT, GOOD, OPEN = "#257de0", "#f47230", "#1c7f46", "#b7791f"
WIDE, HIGH = 15.0, 5.3


def flat_foam(count=108, seed=30, rounds=30):
    """Cells of a flat foam that fill the strip: points evened out, with their images over the four sides."""
    p = np.random.default_rng(seed).uniform([0, 0], [WIDE, HIGH], (count, 2))
    for _ in range(rounds + 1):
        q = np.vstack([p, p * [-1, 1], p * [1, -1], [2 * WIDE, 0] + p * [-1, 1], [0, 2 * HIGH] + p * [1, -1]])
        v = Voronoi(q)
        cells = [v.vertices[v.regions[v.point_region[i]]] for i in range(count)]
        middle = []
        for c in cells:
            x, y = c.T
            cross = x * np.roll(y, -1) - np.roll(x, -1) * y
            area = cross.sum() / 2
            middle.append([((x + np.roll(x, -1)) * cross).sum() / 6 / area, ((y + np.roll(y, -1)) * cross).sum() / 6 / area])
        last, p = p, np.array(middle)
    walls = {tuple(sorted(r)): v.vertices[w] for r, w in zip(v.ridge_points, v.ridge_vertices) if max(r) < count and min(w) >= 0}
    return last, cells, walls


def way_through(p, walls, start, stop, follow):
    """Cells from one place to another that keep close to a given curve and cross no short wall."""
    near = lambda at: int(np.argmin(np.linalg.norm(p - at, axis=1)))
    a, b = near(start), near(stop)
    cost, before, todo = {a: 0.}, {}, [(0., a)]
    while todo:
        c, i = heapq.heappop(todo)
        if i == b:
            break
        for (m, n), w in walls.items():
            if i in (m, n) and np.linalg.norm(w[0] - w[1]) > .42:
                j = n if i == m else m
                new = c + np.linalg.norm(p[i] - p[j]) * .25 + 2 * (p[j, 1] - follow(p[j, 0])) ** 2
                if new < cost.get(j, 1e9):
                    cost[j], before[j] = new, i
                    heapq.heappush(todo, (new, j))
    row = [b]
    while row[-1] != a:
        row.append(before[row[-1]])
    return row[::-1]


def closed_row(walls, row, p, near):
    """Three voxels that all touch, away from the row and from the picture's rim, closest to a given place."""
    touch = {}
    for i, j in walls:
        touch.setdefault(i, set()).add(j), touch.setdefault(j, set()).add(i)
    taken = set(row) | {j for i in row for j in touch[i]}
    trios = [(i, j, k) for i, j in walls for k in touch[i] & touch[j] if k > max(i, j) and not {i, j, k} & taken and p[[i, j, k], 1].min() > .9]
    return min(trios, key=lambda t: np.linalg.norm(p[list(t)].mean(0) - near))


def draw_row(ax):
    p, cells, walls = flat_foam()
    row = way_through(p, walls, [1.9, 3.2], [13.1, 3.7], lambda x: 3.75 + .3 * np.sin((x - 1.5) * .8))
    ring = closed_row(walls, row, p, [7.6, 1.5])
    for i, c in enumerate(cells):
        ax.add_patch(Polygon(c, closed=True, facecolor=ROW if i in row or i in ring else CELL, edgecolor=LINE, lw=1.3, zorder=1))
    wall = lambda i, j: walls[tuple(sorted((i, j)))].mean(0)
    dot = lambda i, g: p[i] + .56 * (g - p[i])
    gate = [wall(i, j) for i, j in zip(row, row[1:])]
    for i, j in list(zip(row, row[1:])) + [(ring[0], ring[1]), (ring[1], ring[2]), (ring[2], ring[0])]:
        a, b = dot(i, wall(i, j)), dot(j, wall(i, j))
        ax.plot(*np.array([a, b]).T, color=SHARED, lw=5, solid_capstyle="round", zorder=4)
        for q in (a, b):
            ax.add_patch(Circle(q, .125, color=SHARED, zorder=5))
    for i, g in ((row[0], gate[0]), (row[-1], gate[-1])):
        q = p[i] - .42 * (g - p[i]) / np.linalg.norm(g - p[i])
        ax.add_patch(Circle(q, .27, color=LEFT, alpha=.25, zorder=4))
        ax.add_patch(Circle(q, .16, color=LEFT, zorder=5))
    ax.set_xlim(.45, WIDE - .45), ax.set_ylim(.3, HIGH - .3), ax.set_aspect("equal"), ax.axis("off")
    return p[list(ring)].mean(0)


def mark(fig, x, y, good):
    ax = fig.add_axes([x, y, .03, .03 * fig.get_figwidth() / fig.get_figheight()])
    ax.set_xlim(-1, 1), ax.set_ylim(-1, 1), ax.axis("off")
    ax.add_patch(Circle((0, 0), .95, color=GOOD if good else OPEN))
    if good:
        ax.plot([-.45, -.12, .48], [.02, -.36, .38], color="white", lw=3, solid_capstyle="round", solid_joinstyle="round")
    else:
        ax.text(0, -.06, "?", color="white", fontsize=17, weight="bold", ha="center", va="center")


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans"})
    fig = plt.figure(figsize=(12.4, 7.3), dpi=160, facecolor="white")
    fig.text(.03, .952, "Each voxel of a row shares its one whole unit of turning with its two neighbors. At both ends half a unit is left over.",
             fontsize=12.6, weight="bold", color=INK, va="center")
    ax = fig.add_axes([.03, .375, .94, .535])
    ring = draw_row(ax)
    fig.text(.03, .343, "positron, with half a unit", fontsize=11.5, color=LEFT, weight="bold", va="center")
    fig.text(.97, .343, "electron, with half a unit", fontsize=11.5, color=LEFT, weight="bold", va="center", ha="right")
    at = fig.transFigure.inverted().transform(ax.transData.transform(ring))
    fig.text(at[0], .343, "a row closed round three voxels", fontsize=11.5, color=SHARED, weight="bold", va="center", ha="center")
    tests = ((True, "The half unit travels\nwith the electron", "if walls hold twisting about\nas firmly as sliding"),
             (True, "One light electron, with\na matching positron", "if voxels roll on each other\nand electrons can't share a place"),
             (False, "Two electrons can't\nshare a place", "a row can't close round three\nvoxels without it. What in a\nvoxel does it is still open"))
    for i, (good, head, small) in enumerate(tests):
        x = .03 + i * .325
        mark(fig, x, .205, good)
        fig.text(x + .042, .262, head, fontsize=12.4, weight="bold", color=INK, va="top", linespacing=1.35)
        fig.text(x + .042, .163, small, fontsize=11, color=SOFT, va="top", linespacing=1.4)
    fig.savefig(re.HERE / "half_left_over_in_foam.png")


if __name__ == "__main__":
    main()
