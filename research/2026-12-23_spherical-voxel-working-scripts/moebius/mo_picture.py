"""The step's picture: one seam and its two hands; the ring of 1994 and a seam on one curve; how long a hand lasts by
itself; and the twist that does belong to the electron. Numbers come from out/*.json."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                                   # noqa: E402
import numpy as np
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon
import mo_lib as m

INK, SOFT, LINE, CELL = '#191919', '#666666', '#c9c9c9', '#eef0f3'
BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'              # slots 1 to 3 of the checked palette
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11.5, 'text.color': INK, 'axes.edgecolor': LINE, 'axes.labelcolor': SOFT,
                     'xtick.color': SOFT, 'ytick.color': SOFT})
sm, lv = m.load('seam'), m.load('levels')

fig = plt.figure(figsize=(15.2, 11.0), dpi=110, facecolor='white')
fig.text(0.030, 0.963, 'Three voxels round a seam: a Möbius strip that rocks, and a twist that is the electron\'s', fontsize=19, weight='bold')
fig.text(0.030, 0.937, 'Worked on paper. That a wall asks for half a turn is put in by hand.', fontsize=12, color=SOFT)


def rot(deg):
    return np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])


def seam(ax, c, R, phases=None, color=INK, labels=True):
    """Three voxels round a seam; a dial in each shows its phase."""
    hexa = np.array([c + R * rot(60 * k + 30) for k in range(6)])
    ax.add_patch(Polygon(hexa, closed=True, fc=CELL, ec='none', zorder=1))
    for a in (90, 210, 330):
        ax.plot(*np.array([c, c + R * rot(a)]).T, color=INK, lw=2.4, zorder=3, solid_capstyle='round')
    ax.add_patch(Circle(c, 0.09, fc=INK, ec='none', zorder=4))
    if phases is None:
        return
    for a, p in zip((30, 150, 270), phases):
        d = c + 0.56 * R * rot(a)
        ax.add_patch(Circle(d, 0.21 * R, fc='white', ec=SOFT, lw=1.2, zorder=4))
        ax.add_patch(FancyArrowPatch(d, d + 0.19 * R * rot(90 - p), arrowstyle='-|>', mutation_scale=15, lw=2.3, color=color, shrinkA=0, shrinkB=0, zorder=5))
        e = c + 0.90 * R * rot(a) if a != 270 else c + 0.88 * R * rot(a)
        ax.text(e[0] + (0.10 if a == 30 else -0.10 if a == 150 else 0), e[1] - 0.05, '%d°' % p, ha='center', va='center', fontsize=11.5, color=INK, zorder=6)


# ---------------------------------------------------------------------------------------------- one seam, two hands
ax = fig.add_axes([0.030, 0.515, 0.530, 0.375])
ax.set_xlim(0, 13.0)
ax.set_ylim(-0.35, 6.45)
ax.set_aspect('equal')
ax.axis('off')
fig.text(0.030, 0.8985, 'One seam: two hands, and three ways from one to the other', fontsize=13.5, weight='bold')
for c, ph, col, name in ((np.array([2.45, 3.55]), (0, 120, 240), BLUE, 'one hand'), (np.array([10.55, 3.55]), (120, 0, 240), ORANGE, 'the other hand')):
    seam(ax, c, 2.35, ph, col)
    sg = 1 if col == BLUE else -1
    th = np.radians(np.linspace(100, 380, 80) if sg > 0 else np.linspace(80, -200, 80))
    q = c + 0.42 * np.c_[np.cos(th), np.sin(th)]
    ax.plot(*q[:-6].T, color=col, lw=2.6, zorder=6)
    ax.add_patch(FancyArrowPatch(q[-9], q[-1], arrowstyle='-|>', mutation_scale=16, lw=2.6, color=col, shrinkA=0, shrinkB=0, zorder=6))
    ax.text(c[0], 0.80, name, ha='center', fontsize=12.5, weight='bold')
ax.add_patch(FancyArrowPatch((5.25, 3.9), (7.75, 3.9), arrowstyle='<|-|>', mutation_scale=20, lw=2.4, color=INK))
ax.text(6.5, 4.22, 'rocks both ways', ha='center', fontsize=12)
ax.text(6.5, 3.42, 'each way over trades\nthe phases of one pair:\nphase kept, at no cost', ha='center', va='top', fontsize=11, color=SOFT, linespacing=1.4)
ax.text(0, -0.20, 'Every wall asks for 180° and gets 120°, so half of what the walls could give stays as strain. In the lab, heat lets the ring settle in one hand.',
        fontsize=11, color=SOFT)

# ------------------------------------------------------------------------------------------ the ring of 1994, one curve
ax = fig.add_axes([0.640, 0.590, 0.325, 0.285])
fig.text(0.590, 0.8985, 'One rule for the lab\'s ring of 1994 and for a voxel\'s seam', fontsize=13.5, weight='bold')
s = np.array(sm['flux_by_size'])
ax.semilogx(s[:, 0], s[:, 1], color=BLUE, lw=2.2, zorder=3)
kel = sm['foam'][0]
x0 = kel['ampere'] * kel['coil_mu0d'] * m.MU0 * m.D / (m.H / m.Q)
pts = ((x0, kel['flux_median']), (sm['ring']['LI'], sm['ring']['states']['three alike']['flux']))
for x, y in pts:
    ax.plot([x], [y], 'o', ms=10, color=ORANGE, mec='white', mew=2, zorder=5)
ax.text(x0 * 0.62, 0.045, 'a voxel\'s seam:\n%.1f × 10⁻⁵ quanta,\nwalls 60° off' % (1e5 * kel['flux_median']), fontsize=11.5, linespacing=1.4)
ax.text(4.5, 0.375, 'the lab\'s ring:\n%.3f quanta,\nwalls %.1f° off' % (pts[1][1], sm['ring']['states']['three alike']['off'][0]), fontsize=11.5, va='center', linespacing=1.4)
ax.set_xlim(1e-6, 4e3)
ax.set_ylim(0, 0.55)
ax.set_yticks([0, .1, .2, .3, .4, .5])
ax.grid(axis='y', color='#ececec', lw=1)
ax.set_axisbelow(True)
for k in ('top', 'right', 'left'):
    ax.spines[k].set_visible(False)
ax.tick_params(length=0, pad=6)
ax.set_xlabel('coil of the loop times current of a wall, in quanta of flux')
ax.set_ylabel('flux the loop holds by itself, in quanta')

# ------------------------------------------------------------------------------------------------ how long a hand lasts
ax = fig.add_axes([0.085, 0.085, 0.410, 0.315])
fig.text(0.030, 0.437, 'By itself a voxel\'s seam does not keep a hand', fontsize=13.5, weight='bold')
al = [(r['J_over_E2'], r['per_second']) for r in lv['alone']]
al = np.array(al)
ax.loglog(al[:, 0], al[:, 1], color=BLUE, lw=2.2, zorder=3)
kp = lv['keep']
from numpy import exp, log, pi, sqrt                              # noqa: E402
cc = np.polyfit(1 / sqrt(np.array(kp['points'])[:, 0]), kp['left'], 1)[1] if len(kp['left']) == len(kp['points']) else np.polyfit(1 / sqrt(np.array(kp['points'])[-len(kp['left']):, 0]), kp['left'], 1)[1]
q = np.geomspace(100, 5000, 300)
ln = cc + 0.75 * log(q) - kp['slope'] * sqrt(q) + log(17.0 / m.H)
ax.loglog(q, exp(ln), color=BLUE, lw=2.2, ls=(0, (5, 3)), zorder=3)
one = kp['needs']['one second']
e0, e1 = min(r['J_over_move'] for r in sm['foam']), max(r['J_over_move'] for r in sm['foam'])
ax.axvspan(e0, e1, color='#dfe3e8', lw=0, zorder=1)
ye = np.interp(log(0.13), log(al[:, 0]), log(al[:, 1]))
ax.plot([0.13], [exp(ye)], 'o', ms=10, color=ORANGE, mec='white', mew=2, zorder=5)
ax.plot([one], [1], 'o', ms=10, color=ORANGE, mec='white', mew=2, zorder=5)
ax.text(0.20, 1e29, 'at the lock\'s edge:\n2 × 10³⁴ times a second', fontsize=11.5, va='center', linespacing=1.4)
ax.text(one * 0.30, 3e4, 'to keep it for one second\nwalls must hold some\n%s times as strongly' % format(int(round(one / 0.13, -3)), ','), fontsize=11.5, ha='right', va='center', linespacing=1.4)
ax.set_xlim(0.01, 5000)
ax.set_ylim(1e-6, 1e37)
ax.set_yticks([1, 1e10, 1e20, 1e30], ['1', '10¹⁰', '10²⁰', '10³⁰'])
ax.set_xticks([0.01, 0.1, 1, 10, 100, 1000], ['0.01', '0.1', '1', '10', '100', '1,000'])
ax.minorticks_off()
ax.grid(axis='y', color='#ececec', lw=1)
ax.set_axisbelow(True)
for k in ('top', 'right', 'left'):
    ax.spines[k].set_visible(False)
ax.tick_params(length=0, pad=6)
ax.set_xlabel('strength of a wall over the cost of moving one charge (dashed: carried on by the known law)')
ax.set_ylabel('changes of hand per second')

# ------------------------------------------------------------------------------------------- the electron's own twist
ax = fig.add_axes([0.585, 0.045, 0.400, 0.375])
ax.set_xlim(0, 10.4)
ax.set_ylim(0, 8.35)
ax.set_anchor('W')
ax.set_aspect('equal')
ax.axis('off')
fig.text(0.590, 0.437, 'The electron\'s own twist: half a turn at every wall', fontsize=13.5, weight='bold')
c = np.array([2.95, 4.75])
seam(ax, c, 2.75)
r = 1.45
for a0, a1 in ((100, 200), (220, 320), (340, 440)):
    t = np.radians(np.linspace(a0, a1, 60))
    p = c + r * np.c_[np.cos(t), np.sin(t)]
    ax.plot(*p[:-5].T, color=INK, lw=2.0, zorder=4)
    ax.add_patch(FancyArrowPatch(p[-8], p[-1], arrowstyle='-|>', mutation_scale=15, lw=2.0, color=INK, shrinkA=0, shrinkB=0, zorder=4))
for a in (90, 210, 330):
    w = c + r * rot(a)
    ax.add_patch(Circle(w, 0.40, fc='white', ec=AQUA, lw=2.2, zorder=6))
    ax.text(*w, '180°', ha='center', va='center', fontsize=10, zorder=7)
ax.text(2.95, 1.42, 'one half of the electron is turned\nclockwise, the other counter-clockwise', ha='center', va='top', fontsize=11, color=SOFT, linespacing=1.4)
ax.text(6.25, 7.15, 'Rounds of the seam', fontsize=11.5, color=SOFT)
for k, (n, t) in enumerate((('1', 'half a turn remains'), ('2', 'a minus sign'), ('3', 'half a turn, minus'), ('4', 'home'))):
    y = 6.40 - 0.95 * k
    ax.add_patch(Circle((6.50, y), 0.30, fc=AQUA if n == '4' else 'white', ec=AQUA, lw=2.0))
    ax.text(6.50, y - 0.01, n, ha='center', va='center', fontsize=11.5, color=INK)
    ax.text(7.02, y, t, va='center', fontsize=12)
ax.text(6.25, 2.62, 'So at every seam of every\nfoam. It is the known rule\nfor an electron\'s hop, and\nneeds no wish of a wall.', fontsize=11, color=SOFT, va='top', linespacing=1.4)

out = os.path.join(m.HERE, 'mobius_seam_and_the_electrons_twist.png')
fig.savefig(out, facecolor='white')
print(out)
