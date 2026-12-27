"""Grant's (2,3) in phase space at a foam's corner: one passage of an electron, two dials, and the trefoil they draw. Writes
a_trefoil_in_a_corners_phase_space.png. Drawn from the numbers of co_braid.py. Usage: co_braid_picture.py [folder to write to]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.patches import Circle, FancyArrowPatch

from co_braid import proof
from co_common import HERE
from co_picture import BLUE, FOUR, INK, ORANGE, PALE, RIM, SOFT, look

WIDE, THIN = 2., .82                                    # the torus


def torus(p, q):
    return np.stack([(WIDE + THIN * np.cos(q)) * np.cos(p), (WIDE + THIN * np.cos(q)) * np.sin(p), THIN * np.sin(q)], -1)


def seen(points, tilt):
    """On the sheet, looked at from above at so many degrees; and how near to the one who looks."""
    a = np.radians(tilt)
    x, y, z = np.moveaxis(np.asarray(points), -1, 0)
    return np.stack([x, y * np.sin(a) + z * np.cos(a)], -1), -y * np.cos(a) + z * np.sin(a)


def hidden(points, tilt, far=5., many=600):
    """Is there some of the torus between a point on it and the one who looks?"""
    a = np.radians(tilt)
    to = np.array([0, -np.cos(a), np.sin(a)])
    way = points[:, None] + np.linspace(.03, far, many)[None, :, None] * to
    r = np.hypot(np.hypot(way[..., 0], way[..., 1]) - WIDE, way[..., 2])
    return (r < THIN - 1e-3).any(1)


def corner(ax):
    ends = look(FOUR, 28) * 1.0
    for i in range(4):
        ax.plot(*np.array([[0, 0], ends[i]]).T, color=RIM, lw=7, solid_capstyle="round", zorder=1)
    into, out = ends[1], ends[0]
    t = np.linspace(0, 1, 60)[:, None]
    way = (1 - t) ** 2 * (1.12 * into) + 2 * t * (1 - t) * np.array([.12, .02]) + t ** 2 * (1.12 * out)
    ax.plot(*way[:-4].T, color=INK, lw=1.8, zorder=4)
    ax.add_patch(FancyArrowPatch(way[-6], way[-1], arrowstyle="-|>", mutation_scale=15, color=INK, lw=0, zorder=5))
    ax.add_patch(Circle((0, 0), .1, color=INK, zorder=6))
    ax.text(*(1.12 * into + [.03, -.13]), "electron in", ha="center", va="top", color=INK, fontsize=9.5)
    ax.text(*(1.12 * out + [0, .06]), "out", ha="center", va="bottom", color=INK, fontsize=9.5)
    ax.annotate("the corner's\nhalf unit of\nturning", (-.09, .04), (-.78, .62), color=INK, fontsize=9.5, ha="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1), zorder=7)
    ax.set_xlim(-1.4, 1.5), ax.set_ylim(-1.05, 1.4), ax.set_aspect("equal"), ax.axis("off")


def dial(ax, angle, color, top, below):
    """A spiral for as many rounds as the needle makes."""
    a = np.unwrap(angle)
    a = a - a[0]
    r = .52 + .36 * a / a[-1] * (a[-1] / (6 * np.pi))
    p = np.c_[r * np.sin(a), r * np.cos(a)]
    ax.add_patch(Circle((0, 0), 1, facecolor="white", edgecolor=RIM, lw=1.6))
    for k in range(12):
        c, s = np.cos(k * np.pi / 6), np.sin(k * np.pi / 6)
        ax.plot([.94 * c, c], [.94 * s, s], color=RIM, lw=1.2)
    ax.plot(*p[:-12].T, color=color, lw=2.6, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch(p[-20], p[-1], arrowstyle="-|>", mutation_scale=16, color=color, lw=0, zorder=5))
    ax.plot([0, 0], [0, .5], color=INK, lw=2, solid_capstyle="round"), ax.add_patch(Circle((0, 0), .05, color=INK))
    ax.text(0, 1.12, top, ha="center", va="bottom", color=INK, fontsize=11, fontweight="bold")
    ax.text(0, -1.12, below, ha="center", va="top", color=SOFT, fontsize=9, linespacing=1.3)
    ax.set_xlim(-1.3, 1.3), ax.set_ylim(-1.75, 1.45), ax.set_aspect("equal"), ax.axis("off")


def ring(ax, first, second, tilt=52):
    """The first needle's angle goes the long way round, the second one's the short way."""
    p, q = np.meshgrid(np.linspace(0, 2 * np.pi, 220), np.linspace(0, 2 * np.pi, 110))
    at, near = seen(torus(p, q), tilt)
    n = np.stack([np.cos(q) * np.cos(p), np.cos(q) * np.sin(p), np.sin(q)], -1)
    a = np.radians(tilt)
    face = n @ np.array([0, -np.cos(a), np.sin(a)])
    light = np.clip(n @ np.array([-.35, -.35, .87]), 0, 1)
    order = np.argsort(near[:-1, :-1].ravel())
    corners = [at[i:i + 109 if i else -1, j:j + 219 if j else -1].reshape(-1, 2) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1))]
    quads = np.stack(corners, 1)[order]
    tone = np.clip(.83 + .17 * light[:-1, :-1].ravel()[order], 0, 1)[:, None]
    base = np.array(matplotlib.colors.to_rgb(PALE))
    keep = face[:-1, :-1].ravel()[order] > -.02
    ax.add_collection(PolyCollection(quads[keep], facecolors=np.clip(base * tone[keep] * 1.03, 0, 1), edgecolors="face", lw=.3, zorder=1))
    line = torus(first, second)
    xy, _ = seen(line, tilt)
    back = hidden(line, tilt)
    pieces = np.stack([xy, np.roll(xy, -1, 0)], 1)
    ax.add_collection(LineCollection(pieces[back], colors=RIM, lw=1.6, zorder=2, capstyle="round"))
    ax.add_collection(LineCollection(pieces[~back], colors="white", lw=6.5, zorder=3, capstyle="round"))
    ax.add_collection(LineCollection(pieces[~back], colors=INK, lw=3, zorder=4, capstyle="round"))
    ax.set_xlim(-3.05, 3.05), ax.set_ylim(-2.95, 2.75), ax.set_aspect("equal"), ax.axis("off")


if __name__ == "__main__":
    a = np.arange(1600) / 1600 * np.pi / 2              # the half unit's own phase while an electron goes in by one port and out by another: a quarter of a cycle
    _, w, x = proof(np.exp(1j * a), 0 * a)
    first, second = np.angle(w), np.angle(x)
    fig = plt.figure(figsize=(11.6, 4.7), dpi=200)
    fig.text(.03, .93, "The trefoil in phase space: one electron passes one corner in one go", fontsize=15, fontweight="bold", color=INK, va="center")
    corner(fig.add_axes([.005, .1, .27, .74]))
    dial(fig.add_axes([.27, .14, .19, .7]), first, BLUE, "2 rounds", "first dial: the half unit's\nphase, read against\nthe four seams")
    dial(fig.add_axes([.46, .14, .19, .7]), second, ORANGE, "3 rounds", "second dial: the same phase,\nread halfway between the\nthree 90 degree axes")
    ring(fig.add_axes([.66, .08, .335, .8]), first, second)
    fig.text(.8275, .075, "one dial the long way round, the other the short way", ha="center", va="center", color=SOFT, fontsize=9)
    fig.text(.03, .075, "If the electron stops at the corner, half way through, both dials go round twice. That is two plain rings and no trefoil.", ha="left", va="center", color=INK, fontsize=9.5)
    fig.savefig(Path(sys.argv[1] if len(sys.argv) > 1 else HERE) / "a_trefoil_in_a_corners_phase_space.png", facecolor="white")
