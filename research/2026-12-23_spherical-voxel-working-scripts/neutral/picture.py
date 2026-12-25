"""Picture for the neutral: three phases on the windows that face along x, y and z; one and two crossings cancel, three add up."""
import itertools
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
bg, ink, soft, col = '#fcfcfb', '#0b0b0b', '#52514e', ['#257de0', '#f47230', '#00b894']
plt.rcParams.update({'font.family': 'DejaVu Sans', 'text.color': ink, 'font.size': 11.5})
f = plt.figure(figsize=(11, 5.9), dpi=200, facecolor=bg)
f.text(.03, .935, 'One or two crossings cancel. Three arrive in step and add up', fontsize=16.5, fontweight='bold')
f.text(.03, .885, 'At each square window a wave picks up 0, 120 or 240 degrees, depending on which way the window faces', color=soft, fontsize=11.5)
A = f.add_axes([.0, .06, .36, .78], projection='3d', computed_zorder=False); A.set_facecolor(bg)
V = np.array([p for s in itertools.product((1, -1), repeat=2) for p in set(itertools.permutations((0, s[0], 2 * s[1])))]); V = np.unique(V, axis=0)
def face(n, d):
    P = V[np.abs(V @ n - d) < 1e-9]; c = P.mean(0); u = P[0] - c; u /= np.linalg.norm(u); w = np.cross(n / np.linalg.norm(n), u); return P[np.argsort(np.arctan2((P - c) @ w, (P - c) @ u))]
view = np.array([np.cos(np.radians(20)) * np.cos(np.radians(38)), np.cos(np.radians(20)) * np.sin(np.radians(38)), np.sin(np.radians(20))]); faces = []
for s in itertools.product((1, -1), repeat=3): faces.append((np.array(s), 3, '#e9e8e2'))
for i in range(3):
    for s in (1, -1): n = np.zeros(3); n[i] = s; faces.append((n, 2, col[i]))
for n, d, c in faces:
    if n @ view > 0: A.add_collection3d(Poly3DCollection([face(n, d)], facecolor=c, edgecolor='#8d8c86', lw=1.1, zorder=3))
A.view_init(20, 38); A.set_xlim(-1.45, 1.45); A.set_ylim(-1.45, 1.45); A.set_zlim(-1.45, 1.45); A.set_box_aspect((1, 1, 1)); A.set_axis_off()
for i, (t, p) in enumerate((('x\n0°', (2, 0, 0)), ('y\n120°', (0, 2, 0)), ('z  240°', (0, 0, 2)))): A.text(*(np.array(p) * 1.02), t, ha='center', va='center', color=ink, fontsize=11, fontweight='bold', zorder=9)
f.text(.18, .07, 'one voxel of Kelvin\'s foam', ha='center', color=soft)
def arrow(ax, x, y, ang, c, L=.8, lab=None):
    dx, dy = L * np.cos(np.radians(ang)), L * np.sin(np.radians(ang)); ax.annotate('', (x + dx, y + dy), (x, y), arrowprops=dict(arrowstyle='-|>,head_width=.32,head_length=.6', lw=2.6, color=c, shrinkA=0, shrinkB=0))
    if lab: ax.text(x + dx * 1.27, y + dy * 1.27, lab, ha='center', va='center', color=ink, fontsize=11.5)
for k, (t, u, r) in enumerate((('through one window', [('x', 0), ('y', 120), ('z', 240)], 'sum: zero'), ('through two', [('y+z', 0), ('x+y', 120), ('z+x', 240)], 'sum: zero'), ('through three', None, 'sum: adds up'))):
    ax = f.add_axes([.375 + .208 * k, .23, .2, .52]); ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.5, 1.5); ax.set_aspect('equal'); ax.axis('off'); ax.text(0, 1.42, t, ha='center', color=ink, fontsize=12.5, fontweight='bold')
    if u:
        for (lab, ang), c in zip(u, col if k == 0 else [soft] * 3): arrow(ax, 0, 0, ang, c, lab=lab)
        ax.plot(0, 0, 'o', ms=6, color=ink, zorder=5)
    else:
        for j, lab in enumerate(('x+y+z', 'y+z+x', 'z+x+y')): arrow(ax, -.95, .55 - .55 * j, 0, ink, L=1.1); ax.text(.72, .55 - .55 * j, lab, ha='center', va='center', fontsize=11.5)
    ax.text(0, -1.42, r, ha='center', color=ink, fontsize=12.5)
f.text(.375, .1, 'So the left and right halves of the electron are tied only through three windows,\nand that tie goes as the cube of the voxels\' swing.', color=soft, fontsize=11.5, va='center', linespacing=1.5)
f.savefig('out/neutral.png', facecolor=bg)
