"""The picture grip_and_node.png (section 9HB): one round of the weak push on a net, four strands ending in one voxel, and how many partners an electron's strand
needs. Levels are read from out/twist_12.json and the count from out/count.json; nothing is calculated here."""
import json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'out', 'twist_12.json')))
C = json.load(open(os.path.join(HERE, 'out', 'count.json')))['Q819_partners']
RIGHT, LEFT, INK, SOFT, LINE, FILL = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9', '#f1f1f1'
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'font.size': 11.5})
fig = plt.figure(figsize=(14.4, 7.5), dpi=150, facecolor='white')
bg = fig.add_axes([0, 0, 1, 1]); bg.set_xlim(0, 14.4); bg.set_ylim(0, 7.5); bg.axis('off')
bg.text(.45, 7.1, 'The weak push takes hold of a label, not of a hand. So each left half brings a twin, and something has to hide it', fontsize=16.2, fontweight='bold', color=INK, va='center')

# 1. levels
bg.text(.45, 6.55, '1.  One full round of the weak push, on a net of 12 voxels a side', fontsize=13, fontweight='bold', color=INK, va='center')
bg.text(.45, 6.24, 'On each strand two left-handed waves go down, and two right-handed twins come up.', fontsize=11.2, color=SOFT, va='center')
ax = fig.add_axes([.07, .15, .385, .635])
lam = np.array(T['lam'])
rows = T['kinds']['other way about']                          # the sense of turning that takes left-handed waves down
near = [sorted(r, key=lambda q: abs(q[0]))[:4] for r in rows]
rest = abs(rows[0][0][0])
hand = {}                                                      # height of each hand's waves at each step, read from the hand of the level itself
for name, s in (('left', -1), ('right', 1)):
    hand[name] = [np.mean([e for e, h in r if h * s > .5]) if 0 < l < 1 and l != .5 else (0. if l == .5 else None) for l, r in zip(lam, near)]
    first = np.sign(hand[name][1])
    hand[name][0], hand[name][-1] = first * rest, -first * rest
assert hand['left'][0] > 0 > hand['right'][0] and all(len([1 for e, h in r if h < -.5]) == 2 for l, r in zip(lam, near) if l not in (0., .5, 1.))
top = np.array([min(abs(e) for e, h in r if abs(e) > max(abs(q[0]) for q in n) + 1e-6) if 0 < l < 1 else rest for l, r, n in zip(lam, rows, near)])
ax.fill_between(lam, top, .56, color=FILL, lw=0); ax.fill_between(lam, -.56, -top, color=FILL, lw=0)
ax.text(.5, .49, 'all other waves', ha='center', va='center', color=SOFT, fontsize=11); ax.text(.5, -.49, 'all other waves', ha='center', va='center', color=SOFT, fontsize=11)
ax.axhline(0, color=LINE, lw=1, zorder=1)
for name, col in (('left', LEFT), ('right', RIGHT)):
    ax.plot(lam, hand[name], color=col, lw=2.2, zorder=3, solid_capstyle='round')
    ax.plot(lam[1:-1], hand[name][1:-1], 'o', ms=7, color=col, mec='white', mew=1.4, zorder=4)
for y, col, name in ((.3, LEFT, 'left-handed'), (-.3, RIGHT, 'right-handed twin')):
    ax.plot([.315], [y], 's', ms=8, color=col); ax.text(.34, y, name, color=INK, fontsize=12, ha='left', va='center')
ax.set_xlim(0, 1); ax.set_ylim(-.56, .56)
ax.set_xticks([0, .25, .5, .75, 1], ['at rest', '', 'half way', '', 'once round']); ax.set_yticks([-.4, -.2, 0, .2, .4])
ax.set_ylabel('energy of a wave, in hops', color=SOFT); ax.set_xlabel('how far the unit quaternions at the contacts are turned', color=SOFT)
ax.tick_params(colors=SOFT, length=0)
for k in ax.spines:
    ax.spines[k].set_visible(False)

# 2. the node
bg.text(7.35, 6.55, '2.  What could hide the twins: a voxel where four strands end together', fontsize=13, fontweight='bold', color=INK, va='center')
bg.text(7.35, 6.24, 'One wave from each strand goes in, none comes out. Charge, spin and label add to nought.', fontsize=11.2, color=SOFT, va='center')
cx, cy = 10.6, 4.72
for (dx, dy), name, q, own in (((-1, .52), 'electron', '\u22121', True), ((1, .52), 'up quark', '+2/3', False), ((-1, -.52), 'down quark', '\u22121/3', False), ((1, -.52), 'up quark', '+2/3', False)):
    n = np.array([dx, dy]) / np.hypot(dx, dy)
    a, b = np.array([cx, cy]) + n * 2.0, np.array([cx, cy]) + n * .62
    bg.plot(*np.array([a, b]).T, color='#ececec', lw=26, solid_capstyle='butt', zorder=1)
    bg.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>,head_length=9,head_width=5', lw=2.4, color=INK if own else SOFT, shrinkA=0, shrinkB=0, mutation_scale=1, zorder=3))
    m = np.array([cx, cy]) + n * 2.12
    ha = 'right' if dx < 0 else 'left'
    bg.text(m[0], m[1] + .13, name, ha=ha, va='center', fontsize=12.5, color=INK, fontweight='bold' if own else 'normal'); bg.text(m[0], m[1] - .15, q, ha=ha, va='center', fontsize=12.5, color=INK)
bg.add_patch(Circle((cx, cy), .58, facecolor='white', edgecolor=INK, lw=1.6, zorder=5))
bg.text(cx, cy + .08, 'adds to', ha='center', va='center', fontsize=10.5, color=SOFT, zorder=6); bg.text(cx, cy - .15, '0', ha='center', va='center', fontsize=14, fontweight='bold', color=INK, zorder=6)

# 3. how many partners
y0 = 2.98
bg.text(7.35, y0, '3.  Why three quark strands: partners alike, charges adding to nought', fontsize=13, fontweight='bold', color=INK, va='center')
X = [7.35, 8.75, 10.55, 12.3]
for x, h in zip(X, ('partners', 'charges of each', 'can all end together', 'electron stays light')):
    bg.text(x, y0 - .37, h, fontsize=11, color=SOFT, va='center')
bg.plot([7.35, 13.95], [y0 - .55] * 2, color=LINE, lw=1)
for i, n in enumerate((1, 2, 3, 4, 5)):
    r, y = C[str(n)], y0 - .78 - .33 * i
    both = r['ways_to_end_together'] > 0 and not r['plain_terms']
    w = 'bold' if n == 3 else 'normal'
    if n == 3:
        bg.fill_between([7.25, 13.95], y - .165, y + .165, color=FILL, lw=0)
    tidy = lambda q: q.replace('-', '\u2212') if q.startswith('-') else ('+' + q if q != '0' else q)
    cells = (f'{n}', ' and '.join(tidy(q) for q in r['charges']), 'yes' if r['ways_to_end_together'] else 'no', 'yes' if not r['plain_terms'] else 'no')
    for x, c in zip(X, cells):
        bg.text(x, y, c, fontsize=12, color=INK if c != 'no' else SOFT, fontweight=w, va='center')
bg.text(7.35, .42, 'Panels 1 and 3 are worked. Panel 2 is worked on one voxel and on small rings only. That a node hides the\ntwins and leaves the electron alone in three dimensions is not shown here. Published work is divided on it.', fontsize=10.3, color=SOFT, va='center', linespacing=1.45)
fig.savefig(os.path.join(HERE, 'grip_and_node.png'))
