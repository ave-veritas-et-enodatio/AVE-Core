"""One picture of the result. Above: the two ways an electron has across an empty voxel, and why the order of two crossings leaves no mark. Below: how far two, three and four electrons on ties are from what really keeps apart.
Writes ties_do_not_keep_two_electrons_apart.png. Reads out/more_*.json (ht_more.py). Put right 2026-12-26, 13:31Z: the chart that stood below held only for the two ends of one line."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, RegularPolygon
from ht_common import np, os, json, HERE, OUT
INK, SOFT, RIM, BLUE, ORANGE, PALE = '#191919', '#666666', '#A9B3C1', '#257DE0', '#F47230', '#E3E9F1'
fig = plt.figure(figsize=(12.6, 11.2), dpi=200); fig.patch.set_facecolor('white')
text = lambda x, y, s, size=13, color=INK, weight='normal', ha='left', va='center': fig.text(x, y, s, fontsize=size, color=color, weight=weight, ha=ha, va=va, linespacing=1.4)
text(.045, .968, 'Half units that cancel inside a voxel do not keep electrons apart', 19, weight='bold')
text(.045, .932, 'With two electrons it looks right. A third and a fourth give it away. And in an empty voxel each wall only knows its own crossing.', 13.5, SOFT)
ax = fig.add_axes([.045, .475, .91, .43]); ax.set_xlim(0, 14.16); ax.set_ylim(0, 5.95); ax.set_aspect('equal'); ax.axis('off')
R = .74; w = R*np.sqrt(3)
def cells(x, y):
    for k in (-1, 0, 1): ax.add_patch(RegularPolygon((x+k*w, y), 6, radius=R, facecolor=PALE if k else 'white', edgecolor=RIM, lw=1.8, zorder=1))
def dot(x, y, c=BLUE, hole=False): ax.add_patch(Circle((x, y), .18, facecolor='white' if hole else c, edgecolor=c, lw=2.6, zorder=4))
def arrow(a, b, c=INK): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=17, lw=2, color=c, shrinkA=9, shrinkB=9, zorder=3))
X = (3.95, 8.07, 12.18)
for y, name in ((4.62, 'First way:\nin, then out'), (2.42, 'Second way:\nout first,\nthen in')): ax.text(0, y, name, fontsize=14.5, weight='bold', va='center', color=INK, linespacing=1.35)
y = 4.62
for x in X: cells(x, y)
dot(X[0]-w, y); arrow((X[0]-w, y), (X[0], y)); dot(X[1], y); arrow((X[1], y), (X[1]+w, y)); dot(X[2]+w, y)
for x, s in zip(X, ('An electron steps in.', 'It steps out.', 'It is on the other side.')): ax.text(x, y-1.0, s, ha='center', fontsize=12.5, color=SOFT)
y = 2.42
for x in X: cells(x, y)
dot(X[0]-w, y); dot(X[0], y, ORANGE, True); dot(X[0]+w, y); arrow((X[0], y), (X[0]+w, y)); dot(X[1]-w, y); dot(X[1], y, ORANGE, True); dot(X[1]+w, y); arrow((X[1]-w, y), (X[1], y)); dot(X[2]+w, y)
for x, s in zip(X, ('The voxel throws one out\nand keeps the hole.', 'The one that steps in\nfills the hole.', 'Same end, but now it is\nthe other electron.')): ax.text(x, y-.84, s, ha='center', va='top', fontsize=12.5, color=SOFT, linespacing=1.3)
ax.text(0, .22, 'If two electrons never share a place, the second way has to count with a minus. With half units at the walls of an\nempty voxel it counts just like the first. Think of two switches on separate circuits: which one you flip first makes no difference.', fontsize=13, color=INK, va='center', linespacing=1.45)
bx = fig.add_axes([.105, .075, .83, .285]); al = {k: [x['extra minus'] for m in (2, 3, 4) for x in json.load(open(os.path.join(OUT, 'more_5%s_%d.json' % (k, m)))) if x['steps'] == 10] for k in 'XAB'}
bx.plot([1.72, 4.12], [0, 0], color=INK, lw=2, zorder=2)
for k, c, off, name in (('A', BLUE, -.07, 'all half units pull alike'), ('B', ORANGE, .07, 'near ones pull more')):
    r = np.array(al[k]).reshape(3, -1); x = np.arange(2, 5)+off; bx.plot(x, r.mean(1), color=c, lw=1.4, alpha=.45, zorder=3)
    for i in range(3): bx.plot([x[i]]*2, [r[i].min(), r[i].max()], color=c, lw=7, solid_capstyle='round', alpha=.30, zorder=3); bx.plot(x[i], r[i].mean(), 'o', color=c, ms=10, mec='white', mew=2, zorder=4)
    bx.text(4.16, r[2].mean(), name, fontsize=12.5, color=INK, va='center')
bx.text(4.16, 0, 'really kept apart', fontsize=12.5, color=INK, va='center', weight='bold', bbox=dict(facecolor='white', edgecolor='none', pad=2), zorder=5)
bx.set_xlim(1.72, 4.98); bx.set_ylim(-.14, 1.55); bx.set_yticks([0, .5, 1, 1.5]); bx.set_xticks([2, 3, 4]); bx.set_xticklabels(['two electrons', 'three', 'four'], fontsize=13); bx.tick_params(length=0, labelsize=12, colors=SOFT); [bx.spines[k].set_visible(False) for k in ('top', 'right', 'left', 'bottom')]; bx.grid(axis='y', color=PALE, lw=1, zorder=0)
[lab.set_color(INK) or lab.set_fontsize(13) for lab in bx.get_xticklabels()]
text(.045, .415, 'In numbers: how far off from electrons that really never share a place', 14.5, weight='bold')
text(.045, .388, 'Energy, in units of one ring move, on five voxels. Bars: the range over five draws of random strengths.', 12.5, SOFT)
out = os.path.join(HERE, 'ties_do_not_keep_two_electrons_apart.png'); fig.savefig(out, dpi=200, facecolor='white'); print(out, {k: [round(float(v), 3) for v in np.array(r).reshape(3, -1).mean(1)] for k, r in al.items()})
