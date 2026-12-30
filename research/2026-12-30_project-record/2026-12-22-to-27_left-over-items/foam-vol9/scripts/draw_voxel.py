"""One foam voxel with Volume 9's names on its parts, and one seam seen end on.

Left:  Kelvin's 14-walled voxel (drawn with flat walls). Frame thin, one corner with its four
       seams thick, one wall filled.
Right: three walls at 120 degrees round a seam, and what each carries while a field of steady
       strength turns once round the seam: cos of the angle between the field and the wall's
       normal. Computed, nothing measured.
"""
import itertools
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, FancyArrowPatch, Circle, Arc

plt.rcParams["font.family"] = sys.argv[2] if len(sys.argv) > 2 else "DejaVu Sans"
INK, INK2, FAINT = "#191919", "#5c5c5c", "#b9bec4"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"

# ------------------------------------------------------------------ geometry
V = np.array(sorted({p for a in itertools.product((1, -1), repeat=2)
                     for p in itertools.permutations((0, a[0], 2 * a[1]))}), float)
E = [(i, j) for i in range(24) for j in range(i + 1, 24) if abs(np.linalg.norm(V[i] - V[j]) - np.sqrt(2)) < 1e-9]
normals = [np.array(n, float) for n in itertools.product((1, -1), repeat=3)]
normals += [s * np.eye(3)[k] for k in range(3) for s in (1, -1)]
F = []
for n in normals:
    h = 3 if abs(n).sum() == 3 else 2
    idx = [i for i in range(24) if abs(V[i] @ n - h) < 1e-9]
    c = V[idx].mean(0)
    u = V[idx[0]] - c
    w = np.cross(n, u)
    idx.sort(key=lambda i: np.arctan2((V[i] - c) @ w / np.linalg.norm(w), (V[i] - c) @ u / np.linalg.norm(u)))
    F.append((n / np.linalg.norm(n), idx))
assert len(V) == 24 and len(E) == 36 and len(F) == 14
nb = {i: [b if a == i else a for a, b in E if i in (a, b)] for i in range(24)}
out = {}
for i in range(24):
    s = sum((V[j] - V[i]) for j in nb[i])
    out[i] = -s  # the fourth seam leaves the voxel; the four directions add to zero
    assert abs(np.linalg.norm(out[i]) - np.sqrt(2)) < 1e-9

# view
az, el, D = np.radians(69), np.radians(13), 17.0
fwd = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
right = np.array([-np.sin(az), np.cos(az), 0])
up = np.cross(fwd, right)


def P(x):
    x = np.atleast_2d(x)
    d = D - x @ fwd
    return np.column_stack([x @ right, x @ up]) * (D / d)[:, None]


fig = plt.figure(figsize=(16, 9.0), dpi=125, facecolor="white")
ax = fig.add_axes([0.0, 0.0, 0.645, 1.0])
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-4.98, 4.98)
ax.set_ylim(-4.30, 4.42)

front = [(n, idx) for n, idx in F if n @ (fwd * D - V[idx].mean(0)) > 0]
back = [(n, idx) for n, idx in F if n @ (fwd * D - V[idx].mean(0)) <= 0]
vis = {tuple(sorted((idx[k], idx[(k + 1) % len(idx)]))) for n, idx in front for k in range(len(idx))}
visv = {i for e in vis for i in e}
for n, idx in back:
    ax.add_patch(Polygon(P(V[idx]), closed=True, fc="#eef1f4", ec="none", zorder=1))
for i, j in E:
    if (i, j) not in vis:
        p = P(V[[i, j]])
        ax.plot(p[:, 0], p[:, 1], color="#d2d8dd", lw=1.6, zorder=2, solid_capstyle="round")
light = np.array([0.35, 0.25, 0.9])
light = light / np.linalg.norm(light)
for n, idx in front:
    g = 0.89 + 0.09 * max(0, n @ light)
    ax.add_patch(Polygon(P(V[idx]), closed=True, fc=(g, g + 0.008, g + 0.016), ec="none", alpha=0.72, zorder=3))
WALL, CORNER, SEAM_TO, BODY = 0, 7, 14, 1
ax.add_patch(Polygon(P(V[F[WALL][1]]), closed=True, fc=AQUA, ec="none", alpha=0.45, zorder=4))
for i in range(24):
    p = P(np.array([V[i], V[i] + 0.60 * out[i]]))
    ax.plot(p[:, 0], p[:, 1], color=FAINT if i in visv else "#dfe3e7", lw=1.6, zorder=2.5 if i in visv else 0.5,
            solid_capstyle="round")
for i, j in vis:
    p = P(V[[i, j]])
    ax.plot(p[:, 0], p[:, 1], color="#7d868f", lw=2.0, zorder=5, solid_capstyle="round")
c = CORNER
for j in nb[c]:
    assert tuple(sorted((c, j))) in vis
    p = P(V[[c, j]])
    ax.plot(p[:, 0], p[:, 1], color=BLUE, lw=6.5, zorder=6, solid_capstyle="round")
p = P(np.array([V[c], V[c] + 0.80 * out[c]]))
ax.plot(p[:, 0], p[:, 1], color=BLUE, lw=6.5, zorder=6, solid_capstyle="round")
pc = P(V[c])[0]
ax.plot(*pc, "o", ms=22, mfc=ORANGE, mec="white", mew=2.6, zorder=8)


def tag(at, head, lines, to, side):
    """text block at (x, y) in the panel's own units, leader to a point of the drawing"""
    x, y = at
    ax.text(x, y, head, fontsize=22, fontweight="bold", color=INK, ha="left", va="center", zorder=10)
    for k, t in enumerate(lines):
        ax.text(x, y - 0.40 - 0.335 * k, t, fontsize=15, color=INK2, ha="left", va="center", zorder=10)
    start = (x + side, y - 0.02) if side > 0 else (x - 0.10, y - 0.02)
    ax.plot([start[0], to[0]], [start[1], to[1]], color=INK2, lw=1.5, zorder=9, solid_capstyle="round")
    ax.plot(*to, "o", ms=5.5, color=INK2, zorder=9)


wall_c = P(V[F[WALL][1]].mean(0)[None])[0]
body_c = P(V[F[BODY][1]].mean(0)[None])[0]
seam_c = P((0.45 * V[c] + 0.55 * V[SEAM_TO])[None])[0]
tag((-4.52, 2.62), "Wall", ["2 voxels", "Volume 9: the bond"], wall_c + [-0.15, 0.42], 0.86)
tag((-4.52, -2.05), "Voxel", ["a bubble with 14 walls,", "at one potential inside", "Volume 9: the node"], body_c + [-0.35, -0.1], 1.02)
tag((2.62, 1.62), "Corner", ["4 voxels, 4 seams", "Volume 9: the four-way", "joint, 4 = 1 + 3"], pc + [0.17, 0.17], -1)
tag((2.62, -1.28), "Seam", ["3 voxels, 3 walls", "not in Volume 9"], seam_c, -1)

fig.text(0.030, 0.930, "One foam voxel, with Volume 9's names", fontsize=26, fontweight="bold", color=INK, va="center")
fig.text(0.030, 0.050, "About 6 corners, 12 seams and 7 walls belong to each voxel. Drawn as Kelvin's voxel, walls flat.",
         fontsize=15, color=INK2, va="center")

# ------------------------------------------------------------------ right: one seam end on
fig.text(0.672, 0.930, "One seam, seen end on", fontsize=26, fontweight="bold", color=INK, va="center")
bx = fig.add_axes([0.672, 0.452, 0.300, 0.425])
bx.set_aspect("equal")
bx.axis("off")
bx.set_xlim(-1.72, 1.72)
bx.set_ylim(-1.32, 1.36)
angs = np.radians([90, 210, 330])
for a, nme in zip(angs, "BCA"):
    d = np.array([np.cos(a), np.sin(a)])
    bx.plot([0, 1.02 * d[0]], [0, 1.02 * d[1]], color=AQUA, lw=7, solid_capstyle="round", zorder=2)
    bx.text(1.24 * d[0], 1.22 * d[1], nme, fontsize=22, fontweight="bold", color=INK, ha="center", va="center")
for a in np.radians([22, 158, 270]):
    bx.text(1.02 * np.cos(a), 0.86 * np.sin(a), "voxel", fontsize=15, color=INK2, ha="center", va="center")
f = np.radians(60)  # straight through wall A, as marked on the curves below
bx.add_patch(FancyArrowPatch((0, 0), (0.62 * np.cos(f), 0.62 * np.sin(f)), arrowstyle="-|>", mutation_scale=26,
                             lw=3.4, color=INK, zorder=5, shrinkA=0, shrinkB=0))
t = np.radians(np.linspace(68, 140, 60))
bx.plot(0.60 * np.cos(t), 0.60 * np.sin(t), color=INK, lw=1.8, zorder=4)
bx.add_patch(FancyArrowPatch((0.60 * np.cos(t[-2]), 0.60 * np.sin(t[-2])), (0.60 * np.cos(t[-1] + .10), 0.60 * np.sin(t[-1] + .10)),
                             arrowstyle="-|>", mutation_scale=16, lw=1.8, color=INK, zorder=4, shrinkA=0, shrinkB=0))
bx.plot(0, 0, "o", ms=17, mfc=BLUE, mec="white", mew=2.2, zorder=6)

cx = fig.add_axes([0.680, 0.205, 0.284, 0.205])
th = np.linspace(0, 360, 721)
styles = ["-", (0, (6, 2.2)), (0, (1.4, 1.6))]
for k, (nme, st) in enumerate(zip("ABC", styles)):
    y = np.cos(np.radians(th - 60 - 120 * k))
    cx.plot(th, y, color=AQUA, lw=2.8, ls=st, zorder=3)
    cx.text(60 + 120 * k, 1.30, nme, fontsize=19, fontweight="bold", color=INK, ha="center", va="center")
cx.axhline(0, color="#c9ced3", lw=1.2, zorder=1)
cx.plot([60, 60], [-1.05, 1.0], color=INK2, lw=1.3, zorder=2)
cx.plot([60, 60, 60], [1.0, -0.5, -0.5], "o", ms=6.5, color=INK2, zorder=4)
cx.set_xlim(0, 360)
cx.set_ylim(-1.12, 1.52)
cx.set_xticks([60, 180, 300])
cx.set_xticklabels(["as drawn", "+120°", "+240°"], fontsize=14, color=INK2)
cx.set_yticks([])
for s in cx.spines.values():
    s.set_visible(False)
cx.tick_params(length=0)
fig.text(0.822, 0.150, "one turn of the field", fontsize=15, color=INK2, ha="center", va="center")
fig.text(0.672, 0.085, "A field that turns round a seam drives", fontsize=15, color=INK2, va="center")
fig.text(0.672, 0.050, "its three walls in three-phase. They add to zero.", fontsize=15, color=INK2, va="center")
fig.add_artist(plt.Line2D([0.646, 0.646], [0.04, 0.955], color="#e2e5e8", lw=1.4))
fig.savefig(sys.argv[1], facecolor="white")
print("saved", sys.argv[1])
