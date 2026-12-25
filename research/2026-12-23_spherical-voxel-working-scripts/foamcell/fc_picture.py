"""The step's picture: a slice of foam whose voxels are each at one potential, with a light wave in the walls; one seam as a
circuit; and what decides between light that runs free and light that is mirrored. Numbers come from out/verdicts.json."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                                   # noqa: E402
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle
from scipy.spatial import Voronoi
from fc_lib import HERE, load
import os

V = load('verdicts')
INK, SOFT, LINE, CELL = '#191919', '#666666', '#c9c9c9', '#e9ebee'
BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'              # slots 1 to 3 of the checked palette
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11.5, 'text.color': INK})

fig = plt.figure(figsize=(15.2, 9.9), dpi=110, facecolor='white')
fig.text(0.026, 0.960, 'A voxel at one potential throughout: light lives in the walls', fontsize=19, weight='bold')
fig.text(0.026, 0.931, 'Worked on paper. Left: a slice of foam with a light wave in it. Right: one seam as a circuit, and what decides whether light runs or is mirrored.',
         fontsize=12, color=SOFT)

# ------------------------------------------------------------------------------------------------ the slice of foam
ax = fig.add_axes([0.026, 0.155, 0.485, 0.755])
W, Hh, share = 8.2, 8.3, 0.27
rng = np.random.default_rng(5)
pts = rng.uniform((-2, -2), (W + 2, Hh + 2), (int((W + 4) * (Hh + 4) / 1.55), 2))
for _ in range(4):                                                # even the points out a little, as in the 'evened' boxes
    vor = Voronoi(np.r_[pts, pts * [-1, 1] - [4, 0], pts * [-1, 1] + [2 * (W + 2), 0], pts * [1, -1] - [0, 4], pts * [1, -1] + [0, 2 * (Hh + 2)]])
    new = []
    for i in range(len(pts)):
        p = vor.vertices[vor.regions[vor.point_region[i]]]
        o = np.argsort(np.arctan2(*(p - p.mean(0)).T[::-1]))
        p = p[o]
        q = np.roll(p, -1, 0)
        a = p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]
        new.append(((p + q) * a[:, None]).sum(0) / (3 * a.sum()))
    pts = np.array(new)
vor = Voronoi(pts)
ax.add_patch(Rectangle((0, 0), W, Hh, color='white', zorder=0))
clip = Rectangle((0, 0), W, Hh, transform=ax.transData, fc='none', ec='none')
ax.add_patch(clip)
for i, r in enumerate(vor.point_region):
    reg = vor.regions[r]
    if -1 in reg or not reg:
        continue
    p = vor.vertices[reg]
    p = pts[i] + (1 - share) * (p - pts[i])                       # every voxel shrunk toward its middle by one and the same share
    g = Polygon(p, closed=True, fc=CELL, ec=LINE, lw=1.0, zorder=1)
    ax.add_patch(g)
    g.set_clip_path(clip)
wave = lambda x: np.sin(2 * np.pi * (x - 0.35) / 7.6)             # one wave across the slice, running to the right
for (i, j), rv in zip(vor.ridge_points, vor.ridge_vertices):
    if -1 in rv:
        continue
    a, b = vor.vertices[rv]
    r = pts[j] - pts[i]
    h, L = np.linalg.norm(r), np.linalg.norm(b - a)
    e = r / h                                                     # across the wall
    foot = (pts[i] + pts[j]) / 2
    lo, hi = sorted(((a - foot) @ (b - a) / L * (1 - share), (b - foot) @ (b - a) / L * (1 - share)))
    along = (b - a) / L                                           # the flat stretch between the two shrunk voxels
    n = 1 if hi - lo < 0.62 else 3
    for q, kind in [(foot + (lo + hi) / 2 * along, 'H' if n == 3 else 'E')] + ([(foot + (lo + x * (hi - lo)) * along, 'E') for x in (0.2, 0.8)] if n == 3 else []):
        if not (0.2 < q[0] < W - 0.2 and 0.2 < q[1] < Hh - 0.2) or hi - lo < 0.2:
            continue
        w = wave(q[0])
        if kind == 'E':                                           # an even field straight up falls E.r across the wall
            f = 0.46 * share * h * abs(w * e[1]) ** 0.7 * np.sign(w * e[1]) * e
            if np.linalg.norm(f) > 0.045:
                ax.add_patch(FancyArrowPatch(q - f, q + f, arrowstyle='-|>', mutation_scale=9, lw=1.9, color=BLUE, shrinkA=0, shrinkB=0, zorder=4))
        elif abs(w) > 0.1:
            rad = 0.092 * np.sqrt(abs(w))
            ax.add_patch(Circle(q, rad, fc='white', ec=ORANGE, lw=1.6, zorder=5))
            if w < 0:                                             # field up and the wave to the right: out of the page
                k = rad * 0.64
                ax.plot([q[0] - k, q[0] + k], [q[1] - k, q[1] + k], color=ORANGE, lw=1.4, zorder=6)
                ax.plot([q[0] - k, q[0] + k], [q[1] + k, q[1] - k], color=ORANGE, lw=1.4, zorder=6)
            else:
                ax.add_patch(Circle(q, rad * 0.34, fc=ORANGE, ec='none', zorder=6))
ax.add_patch(Rectangle((0, 0), W, Hh, fc='none', ec=LINE, lw=1.2, zorder=8))
ax.set_xlim(-0.02, W + 0.02)
ax.set_ylim(-0.02, Hh + 0.02)
ax.set_aspect('equal')
ax.axis('off')
for y, col, t in ((0.129, SOFT, 'Gray: the voxels. No field is inside them.'), (0.105, BLUE, 'Blue: the electric field, across the walls.'),
                  (0.081, ORANGE, 'Orange: the magnetic field, along the walls (dot: out of the page, cross: into it).')):
    fig.patches.append(Rectangle((0.027, y - 0.001), 0.009, 0.0125, transform=fig.transFigure, fc=CELL if col == SOFT else col, ec=SOFT if col == SOFT else 'none'))
    fig.text(0.042, y, t, fontsize=12)
fig.text(0.026, 0.039, 'The wave runs to the right. Walls are drawn thick to be seen. Every voxel is shrunk toward its\n'
         'middle by the same share, so big voxels have thick walls. That makes the ohms the same\neverywhere, with order or without.',
         fontsize=11, color=SOFT, linespacing=1.45, va='center')

# ------------------------------------------------------------------------------------------------ one seam as a circuit
ax = fig.add_axes([0.535, 0.475, 0.45, 0.44])
ax.set_xlim(0, 10.6)
ax.set_ylim(0, 6.75)
ax.set_aspect('equal')
ax.axis('off')


def cap(p, q, color=INK, gap=0.13, plate=0.36):
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n, m = np.array([-u[1], u[0]]), (p + q) / 2
    for s, e in ((-1, p), (1, q)):
        x = m + s * gap * u
        ax.plot([e[0], x[0]], [e[1], x[1]], color=color, lw=1.8, zorder=3)
        ax.plot([x[0] - plate * n[0], x[0] + plate * n[0]], [x[1] - plate * n[1], x[1] + plate * n[1]], color=color, lw=3.0, zorder=3)
    return m


def coil(p, q, color=INK, turns=4, r=0.13, ls='-', lw=1.8):
    p, q = np.array(p, float), np.array(q, float)
    d = np.linalg.norm(q - p)
    u = (q - p) / d
    n = np.array([-u[1], u[0]])
    t = np.linspace(0, 1, 60 * turns)
    x = (d - 2 * r * turns) / 2 + 2 * r * turns * t
    y = abs(np.sin(np.pi * turns * t)) * r * 1.5
    c = p + np.outer(x, u) + np.outer(y, n)
    ax.plot(*np.array([p, c[0]]).T, color=color, lw=lw, ls=ls, zorder=3)
    ax.plot(*c.T, color=color, lw=lw, zorder=3)
    ax.plot(*np.array([c[-1], q]).T, color=color, lw=lw, ls=ls, zorder=3)


ax.text(0, 6.38, 'One seam: three voxels, three walls, one ring', fontsize=13.5, weight='bold')
cen = np.array([2.20, 3.25])
A = [cen + 1.80 * np.array([np.cos(t), np.sin(t)]) for t in np.radians([90, 210, 330])]
for i, name in enumerate('ABC'):
    ax.add_patch(Circle(A[i], 0.56, fc=CELL, ec=SOFT, lw=1.3, zorder=5))
    ax.text(*A[i], name, ha='center', va='center', fontsize=14, weight='bold', zorder=6)
for i in range(3):
    p, q = A[i], A[(i + 1) % 3]
    u = (q - p) / np.linalg.norm(q - p)
    cap(p + 0.56 * u, q - 0.56 * u, BLUE)
t = np.radians(np.linspace(112, 425, 200))
ax.plot(cen[0] + 0.46 * np.cos(t), cen[1] + 0.46 * np.sin(t), color=ORANGE, lw=2.2, zorder=3)
ax.add_patch(FancyArrowPatch(cen + 0.46 * np.array([np.cos(t[-8]), np.sin(t[-8])]), cen + 0.46 * np.array([np.cos(t[-1] + .14), np.sin(t[-1] + .14)]),
                             arrowstyle='-|>', mutation_scale=15, color=ORANGE, lw=2.2, shrinkA=0, shrinkB=0, zorder=3))
x0, x1 = 4.55, 5.75
cap((x0, 5.25), (x0 + 0.9, 5.25), BLUE, plate=0.24)
ax.text(x1, 5.25, 'Each wall is a capacitor: its area over the\ndistance between the two middles.', va='center', fontsize=11.5, linespacing=1.35)
coil((x0, 4.02), (x0 + 0.9, 4.02), ORANGE, turns=3, r=0.12, lw=2.2)
ax.text(x1, 4.10, 'Each seam is a coil in the ring that\nruns through its three walls.', va='center', fontsize=11.5, linespacing=1.35)
yy = 2.55
cap((x0, yy + 0.26), (x0 + 0.9, yy + 0.26), BLUE, plate=0.2, gap=0.1)
coil((x0, yy - 0.30), (x0 + 0.9, yy - 0.30), AQUA, turns=3, r=0.12, lw=2.2)
for xx in (x0, x0 + 0.9):
    ax.plot([xx, xx], [yy - 0.30, yy + 0.26], color=INK, lw=1.8, zorder=2)
ax.text(x1, yy, 'Only when the voxels lock in step:\na second coil, across every wall. Charge\ncrosses as one shared wave, as in a\nsuperconductor.', va='center', fontsize=11.5, linespacing=1.35)
ax.text(0, 0.72, 'Without that coil light passes from 0 Hz up. With it everything below about\n$10^{34}$ Hz comes back (for voxels $3.5\\times10^{-29}$ m apart).',
        fontsize=11.5, color=SOFT, va='center', linespacing=1.4)

# ------------------------------------------------------------------------------------------------ what decides
ax = fig.add_axes([0.538, 0.150, 0.442, 0.235])
L = V['lines']
edge, over = (L['Q1923']['can_stand'][0], L['Q1923']['tried_first']['published']), L['Q1926']['over']
fig.text(0.535, 0.440, 'What decides: a voxel’s couplings against the cost of one charge', fontsize=13.5, weight='bold')
ax.set_xscale('log')
ax.set_xlim(0.0035, 4500)
ax.set_ylim(0, 3)
ax.axvspan(0.0035, edge[0], color='#dbe9fb', lw=0)
ax.axvspan(edge[1], 4500, color='#d5f3ec', lw=0)
ax.text(0.0048, 2.72, 'LOOSE', va='top', fontsize=11.5, weight='bold')
ax.text(0.0048, 2.35, 'Light runs free, at one\nspeed and 377 ohms.', va='top', fontsize=11.5, linespacing=1.35)
ax.text(1.6, 2.72, 'IN STEP', va='top', fontsize=11.5, weight='bold')
ax.text(1.6, 2.35, 'Light is mirrored.', va='top', fontsize=11.5)
ax.text(np.sqrt(edge[0] * edge[1]), 3.10, 'the edge', ha='center', fontsize=11.5)
ax.plot(over, [0.80, 0.80], color=AQUA, lw=9, solid_capstyle='round', zorder=4)
ax.text(3400, 1.62, 'Charges that may share a place and\ncross as freely as electrons: 400 to 850', ha='right', va='center', fontsize=11.5, linespacing=1.3)
ax.add_patch(FancyArrowPatch((over[0] * 0.74, 0.80), (edge[1] * 1.10, 0.80), arrowstyle='-|>', mutation_scale=15, color=SOFT, lw=1.4, shrinkA=0, shrinkB=0))
ax.text(np.sqrt(over[0] * edge[1]) * 1.45, 0.38, 'if walls hold them back by 52 to 59 dB', ha='center', va='center', fontsize=11, color=SOFT)
ax.add_patch(FancyArrowPatch((0.0092, 0.80), (0.0037, 0.80), arrowstyle='-|>', mutation_scale=17, color=BLUE, lw=2.6, shrinkA=0, shrinkB=0, zorder=5))
ax.text(0.0112, 0.80, 'Electrons: at nought.\nNo two of them share\na place.', va='center', fontsize=11.5, linespacing=1.3)
ax.set_yticks([])
ax.set_xticks([0.01, 0.1, 1, 10, 100, 1000])
ax.set_xticklabels(['0.01', '0.1', '1', '10', '100', '1,000'])
ax.minorticks_off()
for s_ in ('left', 'right', 'top'):
    ax.spines[s_].set_visible(False)
ax.spines['bottom'].set_color(LINE)
ax.tick_params(colors=SOFT, length=4, labelsize=11)
fig.text(0.535, 0.074, 'Scale: the couplings of all walls of a voxel together, divided by the cost of one charge\n'
         'on it. That cost is 1.8 times 1/137 of ħc over the spacing, on Kelvin’s foam. To keep\n'
         'such charges apart by itself light’s line would need 150,000 to 320,000 ohms, not 377.', fontsize=11, color=SOFT, va='center', linespacing=1.45)
fig.savefig(os.path.join(HERE, 'voxel_at_one_potential.png'), facecolor='white')
print('drawn')
