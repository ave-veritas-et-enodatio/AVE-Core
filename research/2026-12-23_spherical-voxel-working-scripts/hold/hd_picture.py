"""One picture for the step: the energy of one voxel that shrinks (left), and what the known hold bears against what is asked of it (right). All numbers from out/."""
import re, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
INK, SOFT, GRID, BG = '#1f1f1e', '#6b6a66', '#e6e4dd', '#fcfcfa'
BLUE, ORANGE, AQUA, RED = '#2a78d6', '#eb6834', '#1baf7a', '#e34948'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': GRID, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.labelcolor': SOFT})
def road(kinds):
    """the states found (out/own_in_states.txt): at each width the lowest one; width, energy of the known waves, change of all own levels"""
    s = [(float(m[2]), float(m[3]), float(m[4])) for m in re.finditer(r'^(\S+)\s+width (\S+)\s+known waves\s+(\S+); own level.*of all together\s+(\S+);', open('out/own_in_states.txt').read(), re.M) if m[1].split('_')[1] in kinds]
    s = sorted([(1., 0., 0.)] + [x for x in s if x[0] > .15], reverse=True); q = []
    for x in s:
        if all(x[1] <= y[1] + 1 for y in s if abs(y[0] - x[0]) < .025 and y is not x) or x[0] > .55: q.append(x)
    return np.array(q)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.4, 5.6), gridspec_kw=dict(width_ratios=[1.55, 1], wspace=.34), facecolor=BG)
for z in (ax, bx):
    z.set_facecolor(BG); [z.spines[s].set_visible(False) for s in ('top', 'right', 'left', 'bottom')]; z.tick_params(length=0)
ax.set_xlim(1.02, .12); ax.set_ylim(-400, 200); ax.grid(axis='y', color=GRID, lw=.8); ax.axhline(0, color=SOFT, lw=1)
A3, A5 = road(('A3',)), road(('A5',))
for q, c in ((A3, BLUE), (A5, ORANGE)): ax.plot(q[:, 0], q[:, 1], color=c, lw=2.2, solid_capstyle='round', marker='o', ms=4.5)
ax.plot(A3[:, 0], A3[:, 1] + 20 * A3[:, 2], color=AQUA, lw=2.2, solid_capstyle='round', marker='o', ms=4.5)
r = np.array([[float(x) for x in l.split()[:2]] for l in open('out/row_first.txt').read().split('\n\n')[0].splitlines()[1:]]); ax.plot(np.minimum(r[:, 0], 1), r[:, 1], color=RED, lw=2.2)
ax.text(.70, 158, 'with 20 waves of its own:\nit has a floor', color=INK, fontsize=10.5, va='center', ha='center')
ax.text(.375, 60, 'known waves, halves tied\nloosely: rim at about 45', fontsize=10.5, color=INK, ha='left', va='center')
ax.text(.555, -75, 'known waves,\nhalves tied more\ntightly: rim at\nabout 20', fontsize=10.5, color=INK, ha='right', va='center')
ax.annotate("with the electron's row\nof waves: downhill\nfrom the first step", (.818, -300), (.785, -230), fontsize=10.5, color=INK, ha='left', va='top')
ax.text(.31, -335, 'no floor:\nit goes on falling', color=INK, fontsize=10.5, ha='right', va='center')
ax.set_xlabel("width of the voxel that shrinks (1 = like its neighbors)"); ax.set_ylabel('energy, in beats'); ax.set_xticks([1, .8, .6, .4, .2])
ax.set_title('One voxel that shrinks: a bowl with a rim, and no floor', loc='left', fontsize=13, color=INK, pad=12, fontweight='bold')
HOLD, ASK = '#4a3aa7', '#8a8984'
rows = [('The known hold bears', 16, 39, HOLD), ('Asked: the known kinds of waves', 0, 24, ASK), ("Asked: the shortest rows for all weights", 121, 162, ASK), ("Asked: the electron's row, all kinds", 0, 672, ASK)]
for k, (n, lo, hi, c) in enumerate(rows):
    y = len(rows) - 1 - k; bx.barh(y, hi, height=.42, color=c, alpha=1 if lo == 0 else .45, lw=0)
    if lo: bx.barh(y, lo, height=.42, color=c, lw=0)
    bx.text(0, y + .33, n, fontsize=11, color=INK, va='bottom'); bx.text(hi + 12, y, '%d to %d' % (lo, hi) if lo else '%d' % hi, va='center', fontsize=11, color=INK)
bx.set_xlim(0, 790); bx.set_ylim(-.6, 3.85); bx.set_yticks([]); bx.set_xlabel('electron-like waves a voxel'); bx.grid(axis='x', color=GRID, lw=.8); bx.set_axisbelow(True)
bx.set_title('What the hold carries, what is asked', loc='left', fontsize=12.5, color=INK, pad=12, fontweight='bold')
fig.text(.065, .005, 'Box of 16 voxels. Blue and orange: the least energy found with all neighbors free to give way. Red: neighbors still. Green: blue, with the waves added in those same shapes.\nA beat is 903 J for voxels 3.5e-29 m wide. Paper sums on nets that stand still, un-audited.', fontsize=9, color=SOFT, va='bottom')
fig.subplots_adjust(left=.075, right=.985, top=.9, bottom=.17)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'bowl_without_floor.png', dpi=170, facecolor=BG)
print(A3.round(3).tolist()); print(A5.round(3).tolist())
