"""One picture of the result: a row of voxels through a foam, the half unit left over at both ends, and which of the three tests it passes.
Writes half_left_over_in_foam.png. The foam is a flat one, drawn to look at; nothing is worked out on it."""
import heapq

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon
from scipy.spatial import Voronoi

import re_common as re

INK, SOFT, LINE, CELL, ROW = "#191919", "#666666", "#b9c2cc", "#f7f8fa", "#dfe9f6"
SHARED, LEFT, GOOD, BAD = "#257de0", "#f47230", "#1c7f46", "#c23a2b"
WIDE, HIGH = 15.0, 4.3


def flat_foam(count=88, seed=30, rounds=30):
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


def draw_row(ax):
    p, cells, walls = flat_foam()
    row = way_through(p, walls, [1.9, 1.7], [13.1, 2.5], lambda x: 2.15 + .55 * np.sin((x - 1.5) * .8))
    for i, c in enumerate(cells):
        ax.add_patch(Polygon(c, closed=True, facecolor=ROW if i in row else CELL, edgecolor=LINE, lw=1.3, zorder=1))
    gate = [walls[tuple(sorted(e))].mean(0) for e in zip(row, row[1:])]
    dot = lambda i, g: p[i] + .56 * (g - p[i])
    for i, j, g in zip(row, row[1:], gate):
        a, b = dot(i, g), dot(j, g)
        ax.plot(*np.array([a, b]).T, color=SHARED, lw=5, solid_capstyle="round", zorder=4)
        for q in (a, b):
            ax.add_patch(Circle(q, .125, color=SHARED, zorder=5))
    ends = [2 * p[row[0]] - gate[0]] + gate + [2 * p[row[-1]] - gate[-1]]
    for i, a, b in zip(row, ends, ends[1:]):                            # every voxel's arrow, along the row
        way = (b - a) / np.linalg.norm(b - a)
        under = p[i] - [0, .33]
        ax.add_patch(FancyArrowPatch(under - .3 * way, under + .3 * way, arrowstyle="-|>", mutation_scale=11, color=SOFT, lw=1.3, zorder=3))
    for i, g in ((row[0], gate[0]), (row[-1], gate[-1])):
        q = p[i] - .42 * (g - p[i]) / np.linalg.norm(g - p[i])
        ax.add_patch(Circle(q, .27, color=LEFT, alpha=.25, zorder=4))
        ax.add_patch(Circle(q, .16, color=LEFT, zorder=5))
    ax.set_xlim(.45, WIDE - .45), ax.set_ylim(.3, HIGH - .3), ax.set_aspect("equal"), ax.axis("off")
    return p[row[0]], p[row[-1]]


def mark(fig, x, y, good):
    ax = fig.add_axes([x, y, .03, .03 * fig.get_figwidth() / fig.get_figheight()])
    ax.set_xlim(-1, 1), ax.set_ylim(-1, 1), ax.axis("off")
    ax.add_patch(Circle((0, 0), .95, color=GOOD if good else BAD))
    for a in ([[(-.45, .02), (-.12, -.36), (.48, .38)]] if good else [[(-.38, -.38), (.38, .38)], [(-.38, .38), (.38, -.38)]]):
        ax.plot(*np.array(a).T, color="white", lw=3, solid_capstyle="round", solid_joinstyle="round")


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans"})
    fig = plt.figure(figsize=(12.4, 6.5), dpi=160, facecolor="white")
    fig.text(.03, .945, "Each voxel of a row shares its one whole unit of turning with its two neighbors. At both ends half a unit is left over.",
             fontsize=12.6, weight="bold", color=INK, va="center")
    ax = fig.add_axes([.03, .385, .94, .50])
    draw_row(ax)
    fig.text(.03, .35, "positron, with half a unit", fontsize=11.5, color=LEFT, weight="bold", va="center")
    fig.text(.97, .35, "electron, with half a unit", fontsize=11.5, color=LEFT, weight="bold", va="center", ha="right")
    fig.add_artist(FancyArrowPatch((.31, .35), (.69, .35), transform=fig.transFigure, arrowstyle="-|>", mutation_scale=15, color=SOFT, lw=1.3))
    fig.text(.5, .372, "the voxels' arrows have to point this way, as the electric field does", fontsize=10.5, color=SOFT, ha="center", va="bottom")
    tests = ((True, "The half unit travels\nwith the electron", "if walls hold twisting about\nas firmly as sliding"),
             (True, "One light electron, with\na matching positron", "if voxels roll on each other\nand the arrows follow the field"),
             (False, "Two electrons can't\nshare a place", "not in it: this has\nto be put in"))
    for i, (good, head, small) in enumerate(tests):
        x = .03 + i * .325
        mark(fig, x, .197, good)
        fig.text(x + .042, .262, head, fontsize=12.4, weight="bold", color=INK, va="top", linespacing=1.35)
        fig.text(x + .042, .163, small, fontsize=11, color=SOFT, va="top", linespacing=1.4)
    fig.savefig(re.HERE / "half_left_over_in_foam.png")


if __name__ == "__main__":
    main()
