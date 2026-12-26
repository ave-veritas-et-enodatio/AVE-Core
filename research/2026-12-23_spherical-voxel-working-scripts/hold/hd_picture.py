"""One picture for the step, as corrected after the independent check. Left: how many electron-like waves the known hold bears, for each tie: in a box of 54 voxels, in a large foam, and in a
large foam whose walls stay halfway between two middles. Right: one voxel that shrinks, the lowest energy found at each width, under two rules for how many places a small voxel carries.
All numbers from out/ (springs_54.txt, springs_54_weaker.txt, springs_128.txt, long_endless.txt, rules.txt). The large foam with walls halfway gives way at the softer of its long waves and its short ones."""
import re, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
INK, SOFT, GRID, BG = '#1f1f1e', '#6b6a66', '#e6e4dd', '#fcfcfa'
BLUE, ORANGE, AQUA = '#2a78d6', '#eb6834', '#1baf7a'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': GRID, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.labelcolor': SOFT})
box, short = {}, {}
for f in ('springs_54', 'springs_54_weaker', 'springs_128'):
    for m in re.finditer(r'^([AG]\.\d+)\s+(\S+) at \(.*?\)\s+(\S+) at \(.*?\)\s+(\S+) at \(.*?\)\s+(\S+) at', open('out/%s.txt' % f).read(), re.M): box.setdefault(m[1], float(m[4])); short[m[1]] = min(short.get(m[1], 1e9), float(m[5]))
rows = [l for l in open('out/long_endless.txt') if ', springs' in l]; nums = np.array([[float(x) for x in re.findall(r'\d+\.\d', l)] for l in rows]); large, half = nums[:, :6].min(0), nums[:, 6:12].min(0)
ties = [('0.30 by area', 'A.3'), ('0.50 by area', 'A.5'), ('0.81 by area', 'A.81'), ('0.30 by area over gap', 'G.3'), ('0.50 by area over gap', 'G.5'), ('0.70 by area over gap', 'G.70')]
half = np.minimum(half, [short[k] for _, k in ties])
fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.6, 5.7), gridspec_kw=dict(width_ratios=[1.12, 1], wspace=.2), facecolor=BG)
for z in (ax, bx):
    z.set_facecolor(BG); [z.spines[s].set_visible(False) for s in ('top', 'right', 'left', 'bottom')]; z.tick_params(length=0)
y = np.arange(6)[::-1]; b = np.array([box[k] for _, k in ties])
ax.fill_between([0, 24], -.62, 5.9, color='#f1efe8', lw=0, zorder=0); ax.plot([24, 24], [-.62, 5.9], color=INK, lw=1.4, zorder=2)
for x in (0, 12, 36, 48, 60): ax.plot([x, x], [-.62, 5.9], color=GRID, lw=.8, zorder=1)
for i in range(6): ax.plot([large[i], b[i]], [y[i]] * 2, color=GRID, lw=3, zorder=1, solid_capstyle='round')
ax.scatter(b, y, s=70, facecolor=BG, edgecolor=BLUE, lw=2, zorder=4); ax.scatter(large, y, s=95, color=BLUE, edgecolor=BG, lw=1.5, zorder=5); ax.scatter(half, y, s=80, color=AQUA, marker='D', edgecolor=BG, lw=1.5, zorder=4)
for i, (n, _) in enumerate(ties): ax.text(-1.2, y[i], n, ha='right', va='center', fontsize=10.5, color=INK); ax.text(large[i] + (2.2 if large[i] > 24 else 0), y[i] - .3, '%.0f' % large[i] if abs(large[i] - round(large[i])) < .45 and large[i] < 24 else '%.1f' % large[i], ha='center', va='center', fontsize=10, color=INK)
ax.text(24.5, 5.62, 'known: 24', fontsize=10.5, color=INK, va='center')
ax.set_xlim(0, 64); ax.set_ylim(-1.55, 5.9); ax.set_yticks([]); ax.set_xticks([0, 12, 24, 36, 48, 60]); ax.set_xlabel('electron-like waves that light and the coat can bear')
for x, m, c, f, t in ((1, 'o', BLUE, BLUE, 'large foam'), (16, 'o', BLUE, BG, 'box of 54 voxels'), (38, 'D', AQUA, AQUA, 'large foam, each\nwall kept halfway')):
    ax.scatter([x], [-1.1], s=70, marker=m, facecolor=f, edgecolor=c, lw=2); ax.text(x + 1.8, -1.1, t, fontsize=10, color=INK, va='center')
ax.set_title('A large foam does not bear the known waves', loc='left', fontsize=13, color=INK, pad=12, fontweight='bold', x=-.31)
q = np.array([[float(x) for x in re.findall(r'-?\d+\.\d+', l.split('|', 1)[0][16:] + l.split('|', 1)[1])] for l in open('out/rules.txt') if l[:4] in ('path', 'back', 'low_', 'exac') and l.split()[0] != 'path_A812_24_01'])   # width, full places at .30 .50 .81, places by room at .30 .50 .81; left out: a state in which many voxels have given way at once
def least(c):
    """the lowest energy found at each width, neighboring widths taken together"""
    s = q[np.argsort(-q[:, 0])]; p = [(1., 0.)]
    for r in s:
        if r[c] <= min(t[c] for t in s if abs(t[0] - r[0]) < .022): p.append((r[0], r[c]))
    return np.array(p)
full, room = least(2), least(5)
bx.set_xlim(1.02, .15); bx.set_ylim(-420, 420); bx.grid(axis='y', color=GRID, lw=.8); bx.axhline(0, color=SOFT, lw=1)
bx.plot(full[:, 0], full[:, 1], color=BLUE, lw=2.2, marker='o', ms=5, solid_capstyle='round'); bx.plot(room[:, 0], room[:, 1], color=ORANGE, lw=2.2, marker='o', ms=5, solid_capstyle='round')
bx.text(.60, -215, 'every voxel, however\nsmall, carries a full\nplace for each wave:\nno floor', fontsize=10.5, color=INK, ha='right', va='center'); bx.text(.66, 262, 'places go with\na voxel\'s room:\nno endless fall', fontsize=10.5, color=INK, ha='center', va='center')
bx.set_xlabel('width of the voxel that shrinks (1 = like its neighbors)'); bx.set_ylabel('energy, in beats'); bx.set_xticks([1, .8, .6, .4, .2]); bx.set_title('"No floor" hangs on one rule of counting', loc='left', fontsize=13, color=INK, pad=12, fontweight='bold')
fig.text(.012, .012, 'Left: small pushes, waves of any length, with springs; whole lines give a little less. On the shaded side the hold is too weak. Independently checked.\nRight: box of 16 voxels, halves tied at 0.50 by area. The same shapes under both rules, the lowest found at each width; they were found with the first rule.\nPaper sums on nets that stand still. A beat is 903 J for voxels 3.5e-29 m wide. Nothing here shows that there are voxels.', fontsize=8.7, color=SOFT, va='bottom')
fig.subplots_adjust(left=.165, right=.985, top=.905, bottom=.215)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'large_foam_gives_way.png', dpi=170, facecolor=BG)
print('box', b, 'large', large, 'halfway', half); print(full.round(3).tolist()); print(room.round(3).tolist())
