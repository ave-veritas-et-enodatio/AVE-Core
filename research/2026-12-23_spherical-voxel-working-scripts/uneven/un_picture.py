"""The picture of this step: which pattern of ports changes under a mirror, under trading plus for minus, and under both. The weak force's row is measured
physics; the other two are lines Q2602 and Q2603. Writes which_twist_fits_the_weak_force.png."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, FancyBboxPatch, Polygon
from un_net import HERE

INK, SOFT, LINE, SAME, FILL = '#191919', '#666666', '#dcdcdc', '#e3eefb', '#f4f4f4'
PORTS = ['#257de0', '#f47230', '#00a383', '#8a63d2']
PLUS, MINUS = '#d9480f', '#1c5fb0'
plt.rcParams.update({'font.family': ['Inter', 'DejaVu Sans'], 'text.color': INK})
fig = plt.figure(figsize=(12, 7.1), dpi=160)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 12)
ax.set_ylim(0, 7.1)
ax.axis('off')


def turn(x, y, r, way, color):
    """An arrow that runs round, way = 1 clockwise, -1 the other way."""
    a, b = (215, 500) if way > 0 else (40, 325)
    ax.add_patch(Arc((x, y), 2 * r, 2 * r, theta1=a, theta2=b, color=color, lw=2.4))
    t = np.radians(a if way > 0 else b)
    p, along = np.array([x + r * np.cos(t), y + r * np.sin(t)]), np.array([np.sin(t), -np.cos(t)]) * way
    out = np.array([np.cos(t), np.sin(t)])
    ax.add_patch(Polygon([p + along * .15, p + out * .085, p - out * .085], color=color, lw=0))


def voxel(x, y, order):
    """One voxel with four unlike ports, up, right, down, left."""
    for (dx, dy), i in zip(((0, 1), (1, 0), (0, -1), (-1, 0)), order):
        w = .10 + .045 * i
        ax.plot([x + .30 * dx, x + .52 * dx], [y + .30 * dy, y + .52 * dy], color=PORTS[i], lw=5 + 3.2 * i, solid_capstyle='butt')
    ax.add_patch(Circle((x, y), .32, fc='white', ec=INK, lw=1.6))


def pair(x, y, way):
    """A plus voxel wound one way beside a minus voxel wound the other way."""
    for dx, s, w, c in ((-.43, '+', way, PLUS), (.43, '−', -way, MINUS)):
        turn(x + dx, y, .32, w, c)
        ax.text(x + dx, y - .015, s, ha='center', va='center', fontsize=17, fontweight='bold', color=c)


def grip(x, y, left):
    """What the W takes hold of."""
    for dy, name, hand, c in ((.17, 'electron', 'left' if left else 'right', MINUS), (-.17, 'positron', 'right' if left else 'left', PLUS)):
        ax.text(x, y + dy, '%s-handed %s' % (hand, name), ha='center', va='center', fontsize=10.3, color=c, fontweight='medium')


cols, wide = [4.35, 6.25, 8.15, 10.05], 1.8
rows, high = [4.77, 3.21, 1.65], 1.42
ax.text(.45, 6.62, 'Which twist fits the weak force?', fontsize=17, fontweight='bold', va='center')
ax.text(.45, 6.22, 'Turn the vacuum inside out like a mirror, or trade plus for minus. Does the pattern change?', fontsize=11.2, color=SOFT, va='center')
for x, t in zip(cols, ('As it is', 'Mirror', 'Plus and minus\ntrade places', 'Both at once')):
    ax.text(x, 5.71, t, ha='center', va='center', fontsize=10.8, fontweight='medium', color=INK, linespacing=1.25)

table = [('The weak force', 'What the W takes hold of,\nas measured', grip, (True, False, False, True), None),
         ('Four unlike ports', 'Like four unlike resistors:\nthey don’t know plus\nfrom minus', voxel, ((0, 1, 2, 3), (0, 3, 2, 1), (0, 1, 2, 3), (0, 3, 2, 1)), 'Doesn’t fit'),
         ('Plus and minus voxels\nwound opposite ways', 'Like an NPN and a PNP:\ntrade the rails and you must\ntrade the type', pair, (1, -1, -1, 1), 'Fits')]
for y, (name, sub, draw, forms, verdict) in zip(rows, table):
    n = name.count('\n')
    ax.text(.45, y + .33 + .1 * n, name, fontsize=12.2, fontweight='bold', va='center', linespacing=1.2)
    ax.text(.45, y - .16 - .15 * n - .06 * (sub.count('\n') - 1), sub, fontsize=10, color=SOFT, va='center', linespacing=1.32)
    for i, (x, f) in enumerate(zip(cols, forms)):
        same = f == forms[0]
        ax.add_patch(FancyBboxPatch((x - wide / 2 + .04, y - high / 2 + .02), wide - .08, high - .04, boxstyle='round,pad=0,rounding_size=.07', fc=SAME if same and i else 'white' if not i else FILL, ec=LINE if not i else 'none', lw=1))
        draw(x, y + .10, f)
        if i:
            ax.text(x, y - .57, 'the same' if same else 'changed', ha='center', va='center', fontsize=9.6, color=INK if same else SOFT, fontweight='bold' if same else 'normal')
    if verdict:
        ax.text(11.13, y, verdict, fontsize=11.6, fontweight='bold', va='center', color=INK if verdict == 'Fits' else SOFT)
ax.text(.45, .44, 'Worked on small nets of voxels, not measured. The pair that fits leaves light’s polarization alone. It slows the weak force’s unseen right-handed twin, even to a stop,\nbut nothing tried here removes the twin.', fontsize=9.4, color=SOFT, va='center', linespacing=1.4)
fig.savefig(os.path.join(HERE, 'which_twist_fits_the_weak_force.png'))
