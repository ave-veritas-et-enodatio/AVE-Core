"""Picture: a window that ties all the time slows each particle by its own swing; a window that acts once a beat, as short as it is wide, slows none."""
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
bg, ink, soft, grid, col = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3dd', ['#257de0', '#f47230', '#00b894']
plt.rcParams.update({'font.family': 'DejaVu Sans', 'text.color': ink, 'font.size': 11.5, 'axes.edgecolor': '#b9b8b1', 'xtick.color': soft, 'ytick.color': soft})
f = plt.figure(figsize=(11.6, 6.1), dpi=200, facecolor=bg)
f.text(.03, .94, 'Windows that tie all the time slow each particle by its own swing. Once a beat, none', fontsize=15.5, fontweight='bold')
f.text(.03, .895, 'A window ties a left half to a right one, a beat is light\'s time from voxel to voxel. Each act must be as short as its window is wide', color=soft, fontsize=11.5)
A = f.add_axes([.03, .13, .37, .66]); A.set_xlim(-1.42, 2.3); A.set_ylim(-.65, 5.1); A.axis('off'); T = np.linspace(-.12, 2.12, 1200)
A.text(-1.4, 4.88, 'Once a beat', fontsize=12.5, fontweight='bold'); bell = lambda c: np.exp(-(T - c)**2/2/.085**2)
for y, lab, c, dots in ((4.1, 'corner voxels', (0, 1, 2), 1), (3.2, 'windows between\ncorner voxels', (.5, 1.5), 0), (2.3, 'middle voxels', (.5, 1.5), 1), (1.4, 'windows between\nmiddle voxels', (0, 1, 2), 0)):
    A.text(-1.4, y + .12, lab, va='center', color=ink, fontsize=10.8, linespacing=1.25); A.plot([-.12, 2.12], [y, y], color=grid, lw=1.2, zorder=1)
    if dots: A.plot(c, [y]*len(c), 'o', ms=12, color=ink, zorder=3)
    else: A.fill_between(T, y, y + .52*sum(bell(q) for q in c), color='#8f8bd6', lw=0, zorder=2)
A.text(-1.4, .42, 'All the time', fontsize=12.5, fontweight='bold'); A.text(-1.4, -.13, 'all windows', va='center', fontsize=10.8); A.fill_between([-.12, 2.12], -.32, .02, color='#c9c8c0', lw=0)
for t in (0, 1, 2): A.text(t, -.62, f'{t}', ha='center', color=soft, fontsize=10.8)
A.text(-1.4, -.62, 'time in beats', color=soft, fontsize=10.8)
D = np.array([[float(q) for q in l.split()] for l in open('out/curve.txt') if l[0].isdigit()]); D = D[D[:, 0] <= 4]; B = f.add_axes([.5, .17, .37, .62]); B.set_facecolor(bg)
B.set_xscale('log', base=2); B.axhline(0, color='#8d8c86', lw=1.1, zorder=1); names = ('electron', 'muon', 'tau'); from scipy.interpolate import PchipInterpolator as P
xx = np.linspace(-2, 2, 400)
for k in (2, 1, 0): B.plot(2**xx, P(np.log2(D[:, 0]), 1e3*D[:, k+1])(xx), color=col[k], lw=2.4, zorder=3 + k)
B.plot([1], [0], 'o', ms=10, color=ink, mec=bg, mew=2, zorder=9); B.set_xlim(.25, 4); B.set_ylim(-9.4, 6.6); B.set_xticks([.25, .5, 1, 2, 4]); B.set_xticklabels(['¼', '½', '1', '2', '4']); B.set_yticks([-8, -4, 0, 4]); B.set_yticklabels(['−8', '−4', '0', '+4']); B.grid(axis='y', color=grid, lw=.9); B.set_axisbelow(True); B.tick_params(length=0)
for s in ('top', 'right', 'left'): B.spines[s].set_visible(False)
B.set_xlabel('how long a window acts, against its own width', color=soft, fontsize=10.8, labelpad=8); B.text(.25, 7.0, 'speed against light\'s, in parts per thousand', color=soft, fontsize=10.8)
end = 1e3*D[-1, 1:4]
for k, dy in ((2, 0), (1, -.35), (0, .35)): B.text(4.35, end[k] + dy, f'{names[k]} ' + f'{end[k]:.{2 if k == 0 else 1}f}'.replace('-', '−'), va='center', color=ink, fontsize=11.2); B.plot([4.08], [end[k]], 'o', ms=6, color=col[k], clip_on=False, zorder=10)
B.annotate('all three at\nlight\'s speed', (1.04, .25), (1.45, 3.4), color=ink, fontsize=11.2, arrowprops=dict(arrowstyle='-', color='#8d8c86', lw=1.1, shrinkB=5), va='center', linespacing=1.3); B.text(2.9, -7.55, 'all the time', ha='center', color=soft, fontsize=10.2)
f.text(.03, .035, 'On paper. Nothing found so far makes voxels act in beats like this, and it has to be exact: for the electron to 3 parts in a million billion.', color=soft, fontsize=10.8)
f.savefig('out/once_a_beat.png', facecolor=bg)
